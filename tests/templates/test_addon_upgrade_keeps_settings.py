#!/usr/bin/env python3
"""
Run the real add-on install tasks against a local store.

- An upgrade replaces the release files and keeps the app's own settings.
- An app whose package does not arrive keeps every file it had.
- A dry run names the upgrades and changes nothing.
- A store that gives no answer stops the run, in a dry run too.

Run from repo root:
  python3 tests/templates/test_addon_upgrade_keeps_settings.py
"""

import concurrent.futures
import functools
import http.server
import io
import json
import os
import subprocess
import sys
import tarfile
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TASKS = ROOT / "roles/splunk_docker/tasks/apps.yml"
OLD = {
    ".object_storage_version": "1.0\n",
    "default/app.conf": "version = 1.0\n",
    "bin/dropped_upstream.py": "",
    "local/inputs.conf": "own setting\n",
    "metadata/local.meta": "own rights\n",
    "certs/identity.dat": "own key\n",
    "drivers/own.jar": "own driver\n",
}


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def tree(folder):
    return {str(p.relative_to(folder)): p.read_text() for p in folder.rglob("*") if p.is_file()}


def run(base, name, url, *args):
    """Install into a fresh Splunk folder that holds two old apps; return the result and the apps folder."""
    apps = base / name / "etc/apps"
    for app in ("upgraded", "unreachable"):
        for path, text in OLD.items():
            (apps / app / path).parent.mkdir(parents=True, exist_ok=True)
            (apps / app / path).write_text(text)
    variables = {
        "splunk_docker_addons": [
            {"app_dir": app, "filename": f"test-{os.getpid()}-{name}-{app}.tar"} for app in ("upgraded", "unreachable")
        ],
        "splunk_docker_addons_private": [],
        "splunk_docker_etc_dir": str(base / name / "etc"),
        "splunk_docker_artifact_base_url": url,
        "splunk_docker_user": str(os.getuid()),
        "splunk_docker_group": str(os.getgid()),
    }
    play = [
        {
            "hosts": "localhost",
            "connection": "local",
            "gather_facts": False,
            "vars": variables,
            "tasks": [{"ansible.builtin.include_tasks": str(TASKS)}],
            "handlers": [{"name": "Restart Splunk container", "ansible.builtin.debug": {"msg": "restart"}}],
        }
    ]
    (base / name / "play.json").write_text(json.dumps(play))
    result = subprocess.run(
        ["uvx", "--from", "ansible-core>=2.18,<2.20", "ansible-playbook", "-i", "localhost,"]
        + [str(base / name / "play.json"), *args],
        capture_output=True,
        text=True,
        env={**os.environ, "ANSIBLE_LOCALHOST_WARNING": "false", "ANSIBLE_NOCOLOR": "1"},
    )
    return result, apps


def main():
    errors = []

    def expect(condition, message, result=None):
        if not condition:
            errors.append(f"FAIL: {message}" + (f"\n{result.stdout[-3000:]}{result.stderr[-1000:]}" if result else ""))

    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder)
        store = base / "store"
        store.mkdir()
        (store / "manifest.json").write_text(
            json.dumps({app: {"version": "2.0", "filename": "x"} for app in ("upgraded", "unreachable")})
        )
        # Only the package of "upgraded" is in the store.
        with tarfile.open(store / f"test-{os.getpid()}-real-upgraded.tar", "w") as package:
            for path, text in {"default/app.conf": "version = 2.0\n", "metadata/default.meta": "new\n"}.items():
                entry = tarfile.TarInfo(f"upgraded/{path}")
                entry.size = len(text)
                package.addfile(entry, io.BytesIO(text.encode()))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(store)))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}"

        # The dry run gets the store by name, so it also proves the address lookup.
        lookup = base / "bin/getent"
        lookup.parent.mkdir()
        lookup.write_text("#!/bin/sh\necho 127.0.0.1 store.example.test\n")
        lookup.chmod(0o755)
        os.environ["PATH"] = f"{lookup.parent}:{os.environ['PATH']}"

        with concurrent.futures.ThreadPoolExecutor() as pool:
            real = pool.submit(run, base, "real", url)
            dry = pool.submit(run, base, "dry", f"http://store.example.test:{server.server_port}", "--check")
            silent = pool.submit(run, base, "silent", "http://127.0.0.1:9", "--check")
        server.shutdown()

        result, apps = real.result()
        expect(result.returncode == 0, "the run with one missing package did not finish", result)
        kept = {k: v for k, v in OLD.items() if k.split("/")[0] in ("local", "metadata", "certs", "drivers")}
        expect(
            tree(apps / "upgraded")
            == {**kept, "default/app.conf": "version = 2.0\n", "metadata/default.meta": "new\n"}
            | {".object_storage_version": "2.0\n"},
            f"the upgrade left {tree(apps / 'upgraded')}",
            result,
        )
        expect(tree(apps / "unreachable") == OLD, "an app without a package lost files", result)
        expect("Add-on install failed for [unreachable]" in result.stdout, "the failed app is not named", result)
        expect(not list(Path("/var/tmp").glob(f"splunk-addon-test-{os.getpid()}-*")), "a package stayed on the guest")

        result, apps = dry.result()
        looked_up = result.stdout.partition("Look up object-storage A record on the controller]")[2].splitlines()[1:2]
        expect(looked_up and looked_up[0].startswith("ok:"), "the dry run skips the address lookup", result)
        expect("upgraded: desired=2.0 installed=1.0 → INSTALL" in result.stdout, "the dry run hides the upgrade", result)
        expect(all(tree(apps / app) == OLD for app in ("upgraded", "unreachable")), "the dry run changed an app", result)

        result, apps = silent.result()
        expect(result.returncode != 0, "a silent store did not stop the run", result)
        expect(all(tree(apps / app) == OLD for app in ("upgraded", "unreachable")), "a silent store changed an app", result)

    print("\n".join(errors) or "OK: add-on upgrade keeps the app's settings")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
