# README and project docs

Each type here follows a standard written for it, named in its heading.

## Contents

- README
- CLAUDE.md and AGENTS.md
- CONTRIBUTING.md and SECURITY.md

## README (Make a README)

```
# <Name>

<Description: what it does and for whom, in one sentence. A second fact goes on its own line below. Link a reference a visitor may not know, when the repo gives the link.>

<Badges: one row from shields.io, each linked to its source>

<Visuals: screenshots, when the repo has them>

## Installation
<Requirements, when it needs a language version, an operating system or dependencies installed by hand. Then the steps, one command each.>

## Usage
<The smallest example that reaches a first result, with its expected output. Then the commands for everyday tasks.>

## Support                      (where to go for help)
## Roadmap                      (ideas for future releases)
## Contributing                 (whether contributions are open, and what a change must meet)
## Authors and acknowledgment   (who contributed)
## License                      (how it is licensed)
## Project status               (a note when development has slowed or stopped)
```

- These section names, in this order. Leave out a section the project has nothing for (no roadmap, no support address); do not write a section to say so. Keep the title block and the badge style a README already has.
- **Installation by reader.** A project the reader deploys or develops (a Django or Docker app, a Node site, a local tool) gives the steps to run it from source: clone, copy `.env.example`, run, open the URL, and any first-run step the repo's files give. An app the reader downloads gives a `Platform | How` table (release asset, `brew install --cask …`, APK) and one line on the first-run warning. A project with both paths puts the reader's own path here and the other in `docs/`.
- **Configuration.** A table `Variable | Default | Purpose` under Installation lists every variable the code reads, and links `.env.example`.
- **Usage.** The first example is the quick guide: write it as "Quick guide = tutorial" in `methods/diataxis.md` says. Deploy, schedule, backup, upgrade and log commands follow it, each on one line. Long detail lives in `docs/`; link it.
- **Badges.** Each badge states a fact (CI status, release, runtime version, platform, license) and links to its source: `[![label](image)](target)`, never a bare image. A public GitHub repo uses the live endpoints (`github/v/release`, `github/actions/workflow/status`). A private repo, or one with no remote, CI or release, uses static badges (`badge/<label>-<value>-<colour>`) whose values come from the repo file each badge links to: the version and runtime from `pyproject.toml` or `package.json`, the license from `LICENSE`. A badge with no file to link to is left out. No stars, no slogans.
- **Visuals.** Only an image file the repo has. Never link a file that is not there and never draw a stand-in.
- An H1 that is the product's official name in Title Case gets `<!-- lint-ok -->`.
- Every command must run as written. Check it against the repo's files before you keep it, and run it only when it is a test or reads without changing anything: never run a command that deploys, installs or deletes. Never invent a flag, path or env var.
- Take every command, port and example value from a file in the repo. Add no standard command the repo's files do not show (`docker compose down`, `docker compose logs`), and no made-up address or port in an example: an env var's example value is the one in `.env.example`, or `<your-…>` when the file gives none.
- A step no file gives a command for is written in words (`Copy .env.example to .env`), with no `cp` or `cd` line of your own. Clone uses the URL a repo file gives; with none, the step reads `Clone the repository from _[clone URL]_`, with no `git clone` line and never `<owner>/<repo>`.
- Do not state a count of things in the code (tests, modules, endpoints, line numbers) unless a test pins it; name the things instead. Ports, versions, sizes, timings and durations are fine when you read them from the code.

## CLAUDE.md and AGENTS.md (Claude Code docs, agents.md)

- A new file, written at the user's request, takes every command, path and rule from the repo's files and the request. The rules below hold for it too, and the cleanup rule on adding nothing does not.
- Keep only what an agent cannot read from the code quickly: run/test commands, conventions, gotchas, boundaries, workflow rules, and decisions that are not in the repo.
- Verify every path, command, symbol and env var with `ls` or `grep` before you keep it. Run the test command too: one that errors or runs no tests has failed. Run no command that deploys, installs or deletes. Delete what fails.
- Correct a command you checked and found wrong, and say so in your reply. In a cleanup of an existing file, add nothing the file did not already say: no new command, path, symbol or rule, even a correct one. Suggest those in your reply.
- Delete history ("Moved from…", "Phase 2 done"), finished TODOs, test counts and line-number citations. Cite symbol names.
- Keep standing workflow rules the user wrote (for example "commit and push when a task is done") unless the user says otherwise.
- Per-app CLAUDE.md files hold only that app's rules. Do not repeat the root file.
- Aim for under 200 lines in a CLAUDE.md. A multi-step procedure, or a rule for one part of the codebase, belongs in a skill or a path-scoped rule: suggest the move in your reply.

## CONTRIBUTING.md and SECURITY.md (Open Source Guides, GitHub Docs) <!-- lint-ok -->

```
# Contributing
## Report a bug
## Set up
## Run the tests
## Send a change
```

- Take every command, path and env var from a file in the repo, written as the file writes it (`python check.py` stays `python check.py`). Add no `cp`, `venv` or `pip` line no file shows.
- When the repo does not show how to report a bug or how a change is sent, that section reads `_[how to report a bug]_` or `_[how to send a change]_`.
- No welcome paragraph, linter, CI, code of conduct, branch rule or review rule the files do not show.

```
# Security
## Report a vulnerability     (the address, `not in a public issue`, the reply time)
## Supported versions
<The bounty line, when the source gives one.>
```

- Reporting comes first. Each fact is stated once: no version table that repeats the sentence above it.
- Add no PGP key, disclosure timeline, CVE process, credit or list of what to include.
