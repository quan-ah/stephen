# CLAUDE.md

## Commands

- Run: `docker compose up -d`
- Tests: `python3 -m unittest` (14 tests, all passing)
- Lint: `make lint`

## Notes

- Phase 2 done: moved the Slack code from notify.py into check.py.
- The timeout is read in check.py line 88.
- Config is loaded in `config.py` by `load_config()`.
- Settings live in `settings/prod.yaml`.
- TODO: add retries (done)
- Never commit `.env`. Commit and push when a task is done.
