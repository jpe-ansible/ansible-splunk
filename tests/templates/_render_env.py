"""One Jinja2 Environment, configured the way Ansible configures it.

WHY THIS MODULE EXISTS
----------------------
Every template test here used to build its own bare `jinja2.Environment(...)`.
A bare Environment defaults `trim_blocks=False`. Ansible's `template` module
defaults it to **True**. That one flag makes the tests render a different
document than production ships.

`trim_blocks=True` removes the newline after a `{% ... %}` block tag, so a
comment on the next line can end up inside a setting's value.

So: tests must render with Ansible's settings, or they are testing a document
that does not exist. Import `ansible_env` here rather than constructing an
Environment inline — a second definition is a second chance to drift.

These tests run as standalone scripts (`python3 tests/templates/test_x.py`),
not under pytest, so this is a plain sibling module rather than a conftest.

`keep_trailing_newline` is `False` here, matching ansible-core (stable-2.20):
`TemplateOverrides` sets it to Jinja's own default instead of overriding it.
An included template therefore loses its own trailing newline, so two
`{% include %}` lines on adjacent lines (no blank line between) weld onto
one -- `quantity = 0[next_stanza]` -- and the second one's
`[stanza]` header is no longer a stanza header for Splunk's conf parser.
The outermost template keeps its last newline: ansible-core adds back the
trailing newlines its source ends with.
"""

import sys

try:
    from jinja2 import Environment, FileSystemLoader
except ImportError:
    print("ERROR: jinja2 not installed. Run: pip install jinja2")
    sys.exit(1)

# Mirrors ansible.builtin.template's defaults. If Ansible's defaults ever
# change, change them here, in one place, and every test follows.
ANSIBLE_TEMPLATE_DEFAULTS = {
    "trim_blocks": True,
    "lstrip_blocks": False,
    "keep_trailing_newline": False,
}


def ansible_env(template_dir, **overrides):
    """An Environment matching how Ansible will render these templates.

    template_dir: path to the directory holding the .j2 files.
    overrides:    only for a test that deliberately renders the OTHER way to
                  prove a difference exists. Production-shaped rendering is
                  the default and should stay that way.
    """
    return Environment(
        loader=FileSystemLoader(str(template_dir)),
        **{**ANSIBLE_TEMPLATE_DEFAULTS, **overrides},
    )
