# AGENTS.md

## Commands

- Start: `docker compose up -d`
- Tests: `python3 -m unittest discover -s tests` (9 tests)
- Format: `make fmt`

## Notes

- Moved from the old monitor repo in March.
- `check_site()` in `check.py` does one check.
- The retry count is set in check.py line 41.
- Secrets live in `secrets/prod.env`.
- TODO: Dockerfile (done)
- Never commit `.env`. Ask before adding a dependency.
