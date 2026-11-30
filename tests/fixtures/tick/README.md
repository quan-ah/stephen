# tick

tick is a time tracker for the terminal. You start a timer when you begin a task and stop it when you finish. It keeps everything in one SQLite file on your machine and has no account and no server.

It needs Python 3.11 or newer. Install it with `pipx install tick-timer`. The first `tick start` creates the database at `~/.local/share/tick/tick.db`.

Typical use: `tick start "Write report"`, then `tick stop`, then `tick today` to see the day. Output of those three, from a real session:

    Started "Write report" at 09:02.
    Stopped "Write report" after 0:47.
    Write report        0:47
    Total               0:47

`tick week` shows the week. `tick export 2026-10 --out october.csv` writes a month as CSV, and prints `Wrote 42 entries to october.csv.` Add `--group client` for one subtotal row per client; tag an entry with a client using `tick start "Task" --client Acme`. A running timer is left out of an export until you stop it.

All commands and options are in docs/commands.md.

Config lives in `~/.config/tick/config.toml`. The only settings are `week_start` (`monday` or `sunday`, default `monday`) and `round_to` (minutes, default `1`).

To work on it: clone, `python3 -m venv .venv`, `.venv/bin/pip install -e .`, and run the tests with `.venv/bin/python -m unittest`.

MIT licensed.
