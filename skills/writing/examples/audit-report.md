# Security audit: tick, 2026-09-21

One high finding: `tick sync` sends the API token unencrypted when the server URL starts with `http://`.

## High

- **The sync token travels unencrypted on `http://` servers.** `sync.py:41`. Anyone on the network path can read it and pull the user's entries. Fix: refuse a server URL that is not `https://`.

## Medium

- **The export path is not checked.** `export.py:63`. `--out ../../file` writes outside the working folder, which matters when a script passes the name through. Fix: resolve the path and reject one outside the current folder unless `--force` is given.

## Low

- **The debug log prints the whole config.** `log.py:17`. The token appears in `tick.log` when `--log-level debug` is on. Fix: mask the token before logging.

## Verified clean

No secrets in tracked files or git history. The database file is created with mode 600 (`store.py:22`). Every SQL statement uses bound parameters. There are no third-party dependencies, so there is no lockfile to audit.
