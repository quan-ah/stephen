# Security audit: shelf, 2026-08-14

One high finding: `shelf sync` sends the API key in a query parameter, where proxy and server logs record it.

## High

- **The sync key travels in the query string.** `sync.py:41`. Anyone with access to proxy or server logs can read the key and pull the user's links. Fix: send the key in an `Authorization` header instead.

## Medium

- **The backup path follows symlinks.** `backup.py:63`. `shelf backup out.json` overwrites whatever a symlink points to, which matters when a script writes into a shared folder. Fix: resolve the path and refuse symlinks unless `--follow` is given.

## Low

- **Trace logging writes response headers to disk.** `fetch.py:17`. Session cookies appear in `shelf.log` when `--trace` is on. Fix: strip `Cookie` and `Set-Cookie` headers before logging.

## Verified clean

No secrets in tracked files or git history. The database file is created with mode 600 (`db.py:22`). Every SQL statement uses bound parameters. There are no third-party dependencies, so there is no lockfile to audit.
