---
name: jetlag
description: Use before a test or a repro waits on the clock, or when behaviour depends on time passing — cache and token expiry, refresh intervals, TTLs, retention, trials, schedules, "after N minutes" bugs, date edges such as month end or DST. Moves a running Linux process's clock with SlopKit Jetlag instead of sleeping or editing the limit.
license: EUPL-1.2
---

# Jetlag

`jetlag` shifts the clock a running process sees, static Go and Rust binaries included. A test that would wait 10 minutes takes seconds, and runs the real code with its real limit.

Linux x86-64 only. Shift processes you can throw away: a test run, a local container, a test environment. Needs Jetlag 0.3.0 (`jetlag version`; `jetlag update` raises it). Install with `curl -fsSL https://jetlag.slopkit.dev/install.sh | sh`; `jetlag <command> -h` has the flags. `DO_NOT_TRACK=1` turns telemetry off.

In a Hunt Scenario, use `ctx.clock.shift("15d")` instead: it drives Jetlag and resets the clock (skill `hunt`).

## 1. Find which clock the limit reads

Read the code that decides, then pick:

| The limit compares | Do |
|---|---|
| the wall clock (`SystemTime`, `Date.now`, `time.time`) with a stored time | shift |
| a monotonic clock (`Instant`, `time.Since`, `performance.now`) | shift with `--monotonic` |
| a file's age (`now - mtime`) | shift the process that reads it. File times come from the kernel and stay real, so even a file written a moment ago looks old |
| the database's `now()` | shift the database's processes too |
| nothing: it already waits in a sleep or a timeout | shift with `--wake`: waits that are due end at once, longer ones get shorter. It implies `--monotonic` |
| nothing: `timerfd`, `alarm`, `setitimer` or a socket timeout | these stay on real time. Trigger the work another way, or lower the interval in the settings |

Processes that compare times with each other need the same shift.

After `--monotonic` or `--wake`, three things change:

- Start the program with `jetlag run`. In a process Jetlag did not start, new waits such as Python's `time.sleep(1)` or Rust's `recv_timeout` last longer by the whole offset, and Jetlag warns about it.
- The program then ends when Jetlag is killed, so keep `jetlag run` alive until the test is done.
- Restart the program after a reset: a Go timer set during the shift waits for the shifted time, and Node aborts when its clock goes back to before it started.

## 2. Shift at the right moment

Open the state first (log in, start the session, fill the cache), then shift, then trigger the code that looks at the clock. A process that starts already shifted never lives through the change, so it misses bugs that hit what was open before it.

**You start the program.** No privilege needed, and every process it starts is shifted too:

```sh
jetlag run --offset 0s --listen 127.0.0.1:7420 -- ./server &     # real time at first
jetlag shift --server http://127.0.0.1:7420 --target child --offset 11m
jetlag reset --server http://127.0.0.1:7420 --target child
```

For a one-shot command, `jetlag run --offset 30d -- CMD` is enough.

**It already runs.** Shifting a process you did not start needs root or `CAP_SYS_PTRACE`; without it the answer is `permission_denied`. A rootless container gives you that without `sudo`:

```sh
podman run -d --name t --privileged -v "$(command -v jetlag)":/usr/local/bin/jetlag:ro IMAGE
podman exec t jetlag shift --target pid:1 --offset 11m
```

`pid:` and `tree:` reach only the processes alive at that moment. What they start later runs on real time: if the limit is checked in such a child, start the program with `jetlag run --listen`.

A rootless container has 65536 user ids. Lower any higher uid range the program uses.

## 3. Prove it

- Look for a sign that the time-dependent code ran: a new timestamp, a log line, a changed file. `jetlag status --target …` shows only that the clock moved.
- Run the same steps against the version without the fix. It has to fail, with the error from the report.
- Shift just past the limit: 11 minutes for a limit of 10. A jump of days also ends certificates, tokens and sessions, and then something else fails.

Done when the old version fails, the new one passes, and the time-dependent code visibly ran in both. Say in the report that the clock was shifted, and by how much.

## More

Guide, HTTP API, freezing the clock and Kubernetes: <https://jetlag.slopkit.dev/>.
