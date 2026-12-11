<div align="center">

<img src="assets/logo.svg" width="140" alt="Stephen logo">

# Stephen

A skill for Claude on the web, Claude Code and other agents that sets how every document is written: the method sets the structure, and the dial sets the depth and tone.

[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757)](.claude-plugin/plugin.json)
[![Skill](https://img.shields.io/badge/skill-stephen%3Awriting-blue)](skills/writing/SKILL.md)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Python](https://img.shields.io/badge/python-3-3776AB)](skills/writing/lint.py)

</div>

## Installation

### Claude on the web

1. Download [stephen.zip](https://github.com/quan-ah/stephen/raw/main/dist/stephen.zip).
2. In Claude, open **Settings**, then **Plugins**, then **Browse plugins**.
3. Choose **Add**, then **Upload plugin**, and pick the ZIP.

The skill's check step runs `lint.py`, so code execution must be on. No file lasts between chats on the web: attach your `stephen.local.md` to a chat to use your own rules, and add the corrections Claude gives you to your copy.

### Claude Code

```
claude plugin marketplace add quan-ah/stephen
claude plugin install stephen@stephen
```

Restart Claude Code. The skill appears as `stephen:writing`. Its check step runs `lint.py`, which needs Python 3 and nothing else.

### Other agents

The skill follows the open [Agent Skills](https://agentskills.io) format. Copy the folder `skills/writing` into the folder your agent reads skills from. The project dial is read from `AGENTS.md` as well as `CLAUDE.md`.

## Usage

### Quick guide

You will have a commit message written by a named method and checked for AI tells.

1. Stage a change in any git repository.
2. Ask Claude: `Write the commit message for the staged change.`
   Claude loads `stephen:writing`, fills the commit template and runs the lint on the draft.
3. Ask for another depth or tone: `Make it detailed.`
   The structure stays; only the depth changes.

Next: [document types](docs/document-types.md) · [example outputs](tests/examples.md)

### Which model to use

The skill is made and tested for Sonnet, Haiku and cheaper models. Write with Sonnet: every test scenario passes three attempts of three on it. Haiku gets the structure right and misses one rule of a template in about one document in eight. Opus is not tested. [Test results](tests/results.md) has the figures.

### Features

- **A published method for each document.** Diátaxis for guides, BLUF for email, the Minto Pyramid for a memo, AIDA for a landing page, and more.
- **A dial for depth and tone.** Three depths (ultra-concise, concise, detailed) and three tones (neutral, warm, confident). Add `style: detailed, warm` to a request, or put the style in a `## Writing` section of a project's CLAUDE.md. The dial never changes the structure. [SKILL.md](skills/writing/SKILL.md) gives each type's default.
- **No invented facts.** A detail the request does not give is asked for before the draft, or marked `_[what belongs there]_` in it.
- **A check for AI tells.** [lint.py](skills/writing/lint.py) flags the phrases and patterns a script can match, and [slop.md](skills/writing/slop.md) lists the ones that need a read. Both follow Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing).
- **Edits that change only what you ask.** Ask for shorter, longer or warmer and every other line stays as it is. Ask for a review and you get a list of mismatches before any rewrite. [editing.md](skills/writing/editing.md) has the rules.
- **Your own rules.** Your trade's terms and your corrections go in `~/.claude/stephen.local.md`. The skill reads that file first, and it wins. Another agent can keep the file as `stephen.local.md` in the project.

Writing with the skill takes about 1.6 to 1.8 times the output tokens, and the finished document is about 45% shorter. [Token cost](tests/results.md#writing-with-the-skill-costs-more-output-tokens-and-the-saving-is-in-reading) has the figures.

### Works with

No other plugin is needed. When another skill has already set a document's structure, such as [impeccable](https://github.com/pbakaus/impeccable) for the text of an interface or [superpowers](https://github.com/obra/superpowers) for an implementation plan, Stephen keeps that structure and checks the prose.

### Docs

- [Document types](docs/document-types.md): every type the skill writes, with its method and the method's source.
- [Departures from the sources](docs/deviations.md): every place a template says more or less than its source, and why.
- [Example outputs](tests/examples.md): four scenarios written with and without the skill, with each tell marked.
- [Test results](tests/results.md): all 74 scenarios pass three attempts of three on Sonnet, with the totals for Haiku, which model to use and the limits of the run.
- [Run the full test](tests/plan.md): the rounds that approve a section, and how each run is logged.
- [Test scenarios](tests/scenarios.md): each prompt with its rubric.
- [CLAUDE.md](CLAUDE.md): the rules for changing the skill.

## Contributing

1. Edit the rule: a phrase a script can match goes in `skills/writing/lint.py`, a tell that needs a read goes in `skills/writing/slop.md`, and a structure rule goes under its template in `skills/writing/methods/`.
2. Run `python3 skills/writing/lint.py --self-check`, then the scenarios of the section you changed, as [Run the full test](tests/plan.md) says.
3. Raise `version` in `.claude-plugin/plugin.json`. An installed plugin stays on its version until the number changes.
4. Run `python3 package.py`, which builds `dist/stephen.zip` again for Claude on the web.
5. Commit, then run `claude plugin update stephen@stephen`. The installed plugin is a copy, so an edit is not live until then.

## License

[MIT](LICENSE).

<sub>Last test run: 30 Nov to 11 Dec 2026.</sub>
