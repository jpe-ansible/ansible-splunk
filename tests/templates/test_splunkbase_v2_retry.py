#!/usr/bin/env python3
"""The Splunkbase sync's 429 backoff: bounded retries honoring Retry-After."""

import sys

from _splunkbase_v2_fixtures import THROTTLED_SAMPLE, by_name, env, retry_by_name, sync_play
from _splunkbase_v2_helpers import _pythonize, render, render_fact, render_when

errors = []

# --- the recorded throttled sample must exercise what the sync records -------
if THROTTLED_SAMPLE.get("status") != 429 or "Retry-After" not in THROTTLED_SAMPLE.get("headers", {}):
    errors.append("FAIL: the recorded throttled sample must be a 429 with a Retry-After header")

# --- the 429 backoff: bounded retries honoring Retry-After -------------------
fetch_task = by_name["Fetch the Splunkbase app detail (v2)"]
fetch = fetch_task["ansible.builtin.uri"]
retry_include = by_name["Retry rate-limited app-detail fetches after their Retry-After delay"]
retry_loop = retry_include.get("loop", "")
if "range(0," not in retry_loop or "splunkbase_api_max_retries" not in retry_loop:
    errors.append("FAIL: rate-limit retries must run inside a range() loop bounded by a tunable")
if "| default(" not in retry_loop:
    errors.append("FAIL: the retry cap must stay bounded even when the tunable is unset")
if retry_include.get("when") != "(splunkbase_app_detail.status | default(0)) == 429":
    errors.append("FAIL: retries must run only while the last fetch reported 429")

max_retries = sync_play["vars"].get("splunkbase_api_max_retries")
floor = sync_play["vars"].get("splunkbase_api_retry_floor_seconds")
wait_cap = sync_play["vars"].get("splunkbase_api_retry_max_wait_seconds")
total_cap = sync_play["vars"].get("splunkbase_api_retry_total_cap_seconds")
if not isinstance(max_retries, int) or max_retries < 1:
    errors.append("FAIL: the retry cap must default to a positive integer")
if not isinstance(floor, int) or floor <= 0:
    errors.append("FAIL: the retry floor must default to a positive number of seconds")
if not isinstance(wait_cap, int) or wait_cap <= 0:
    errors.append("FAIL: the per-wait cap must default to a positive number of seconds")
if not isinstance(total_cap, int) or total_cap <= 0:
    errors.append("FAIL: the total-wait cap must default to a positive number of seconds")

reset_budget = by_name["Reset the per-app retry wait budget"]
if reset_budget["ansible.builtin.set_fact"]["splunkbase_retry_wait_total"] != 0:
    errors.append("FAIL: the per-app retry wait budget must reset for every entry")

compute_wait = retry_by_name["Compute the capped Retry-After wait for this attempt"]
wait_expr = compute_wait["ansible.builtin.set_fact"]["splunkbase_retry_wait_seconds"]
throttled = {"status": 429, "retry_after": THROTTLED_SAMPLE["headers"]["Retry-After"]}
wait_context = {
    "splunkbase_api_retry_floor_seconds": floor,
    "splunkbase_api_retry_max_wait_seconds": wait_cap,
}
seconds = _pythonize(render(env, wait_expr, {
    "splunkbase_app_detail": throttled,
    **wait_context,
}))
if seconds != int(THROTTLED_SAMPLE["headers"]["Retry-After"]):
    errors.append(f"FAIL: the wait must honor the recorded Retry-After delay, got {seconds!r}")
unheadered = _pythonize(render(env, wait_expr, {
    "splunkbase_app_detail": {"status": 429},
    **wait_context,
}))
if unheadered != floor:
    errors.append(f"FAIL: a 429 without Retry-After must wait the floor, got {unheadered!r}")
capped = _pythonize(render(env, wait_expr, {
    "splunkbase_app_detail": {"status": 429, "retry_after": wait_cap * 60},
    **wait_context,
}))
if capped != wait_cap:
    errors.append(f"FAIL: a Retry-After above the cap must wait only the cap, got {capped!r}")

budget_guard = retry_by_name["Fail the app when the total retry wait would exceed its bound"]
over_budget = render_when(env, budget_guard, {
    "splunkbase_app_detail": {"status": 429},
    "splunkbase_retry_wait_total": total_cap - floor + 1,
    "splunkbase_retry_wait_seconds": floor,
    "splunkbase_api_retry_total_cap_seconds": total_cap,
})
if over_budget != [True, True]:
    errors.append(f"FAIL: a wait that would exceed the total budget must fail the app, got {over_budget}")
within_budget = render_when(env, budget_guard, {
    "splunkbase_app_detail": {"status": 429},
    "splunkbase_retry_wait_total": total_cap - 2 * floor,
    "splunkbase_retry_wait_seconds": floor,
    "splunkbase_api_retry_total_cap_seconds": total_cap,
})
if within_budget != [True, False]:
    errors.append(f"FAIL: a wait within the total budget must not fail the app, got {within_budget}")
if render_when(env, budget_guard, {
    "splunkbase_app_detail": {"status": 200},
    "splunkbase_retry_wait_total": total_cap,
    "splunkbase_retry_wait_seconds": floor,
    "splunkbase_api_retry_total_cap_seconds": total_cap,
})[0] is not False:
    errors.append("FAIL: a resolved fetch must never hit the total-budget guard")

accumulate = retry_by_name["Accumulate the total retry wait for this app"]
total = render_fact(env, accumulate, {
    "splunkbase_retry_wait_total": floor,
    "splunkbase_retry_wait_seconds": floor,
}, "splunkbase_retry_wait_total")
if total != 2 * floor:
    errors.append(f"FAIL: each wait must add to the per-app total, got {total!r}")

pause_task = retry_by_name["Honor the Retry-After delay from the rate-limited response"]
if render_when(env, pause_task, {"splunkbase_app_detail": {"status": 200}}) != [False]:
    errors.append("FAIL: once the fetch resolves, later retry attempts must not wait again")
paused = _pythonize(render(env,
    pause_task["ansible.builtin.pause"]["seconds"],
    {"splunkbase_retry_wait_seconds": wait_cap}))
if paused != wait_cap:
    errors.append(f"FAIL: the pause must wait the capped computed delay, got {paused!r}")

refetch = by_name["Re-fetch the rate-limited app detail"]
if refetch["ansible.builtin.uri"]["url"] != fetch["url"]:
    errors.append("FAIL: the retry must re-request the same v2 app-detail URL")
if refetch["ansible.builtin.uri"].get("status_code") != [200, 429]:
    errors.append("FAIL: the retry re-fetch must also accept 429 as retryable")
if render_when(env, refetch, {"splunkbase_app_detail": {"status": 429}}) != [True]:
    errors.append("FAIL: a 429 must trigger the capped re-fetch")
if render_when(env, refetch, {"splunkbase_app_detail": {"status": 200}}) != [False]:
    errors.append("FAIL: a successful fetch must stop the retry loop")
if refetch.get("check_mode") is not False:
    errors.append("FAIL: the re-fetch is a read-only probe and must run in check mode")
if refetch.get("failed_when") is not False:
    errors.append("FAIL: the re-fetch must register fail-soft like the initial fetch")

if fetch_task.get("register") != "_splunkbase_fetch_result":
    errors.append("FAIL: the fetch must register into a scratch var consumed by a set_fact carry")
carry = by_name["Carry the fetched app detail for the tasks below"]
if carry["ansible.builtin.set_fact"]["splunkbase_app_detail"] != "{{ _splunkbase_fetch_result }}":
    errors.append("FAIL: the fetched detail must travel as a plain host var (looped-include registers aggregate)")
refetch_task = retry_by_name["Re-fetch the rate-limited app detail"]
if refetch_task.get("register") != "_splunkbase_refetch_result":
    errors.append("FAIL: the re-fetch must register into a scratch var consumed by a set_fact carry")
carry_refetch = retry_by_name["Carry the re-fetched app detail forward"]
if carry_refetch["ansible.builtin.set_fact"]["splunkbase_app_detail"] != "{{ _splunkbase_refetch_result }}":
    errors.append("FAIL: the re-fetched detail must travel as a plain host var")
if render_when(env, carry_refetch, {"_splunkbase_refetch_result": {"skipped": True}}) != [False]:
    errors.append("FAIL: a skipped re-fetch must not clobber the carried detail")
if render_when(env, carry_refetch, {"_splunkbase_refetch_result": {"status": 200}}) != [True]:
    errors.append("FAIL: an executed re-fetch must replace the carried detail")

if errors:
    print("\n".join(errors))
    sys.exit(1)

print("OK: the sync backs off 429s within bounded retry waits")
