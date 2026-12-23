<div align="center">

<img src="assets/logo.svg" width="140" alt="Stephen logo">

# Stephen

A writing skill for coding agents, Claude on the web and other tools that sets how every document is written: the method sets the structure, and the depth sets how much each part holds.

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-writing-blue)](skills/writing/SKILL.md)
[![Claude plugin](https://img.shields.io/badge/Claude-plugin-D97757)](.claude-plugin/plugin.json)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Python](https://img.shields.io/badge/python-3-3776AB)](skills/writing/lint.py)

</div>

## Installation

### `~/.agents/skills` (recommended)

`skills/writing` is the source of the skill and follows the open [Agent Skills](https://agentskills.io) format. Link or copy it into `~/.agents/skills/writing`:

```sh
git clone https://github.com/quan-ah/stephen.git
mkdir -p ~/.agents/skills
ln -s "$PWD/stephen/skills/writing" ~/.agents/skills/writing
```

To install without a symlink, copy `skills/writing` to `~/.agents/skills/writing` instead. The check step runs `lint.py`, which needs Python 3 and nothing else.

### Optional Claude packaging

The repo also ships `.claude-plugin/` and a prebuilt ZIP for Claude environments.

**Claude on the web:**

1. Download [stephen.zip](https://github.com/quan-ah/stephen/raw/main/dist/stephen.zip).
2. In Claude, open **Settings**, then **Plugins**, then **Browse plugins**.
3. Choose **Add**, then **Upload plugin**, and pick the ZIP.

The skill's check step runs `lint.py`, so code execution must be on.

**Claude Code:**

```sh
claude plugin marketplace add quan-ah/stephen
claude plugin install stephen@stephen
```

Restart Claude Code. The skill appears as `stephen:writing`.

## Usage

### Quick guide

You will have a commit message written by a named method and checked for AI tells.

1. Stage a change in any git repository.
2. Ask your agent: `Write the commit message for the staged change.`
   It loads the `writing` skill, fills the commit template and runs the lint on the draft.
3. Ask for another depth or tone: `Make it detailed.`
   The structure stays; only the depth changes.

Next: [document types](docs/document-types.md) · [example outputs](tests/examples.md)

### Which model to use

The skill is made and tested for Sonnet, Haiku and cheaper models. Write with Sonnet: all 68 test scenarios passed three attempts of three on it in 2.0.x (2.1.0 has not had a full run yet). Haiku gets the structure right and misses one rule of a template in about one document in twenty. Opus is not tested. 2.1.1 shipped on a spot check (S4, S27 and S99 on Gemini Neon, judged by Claude Opus 5.5, and S23 loading on Gemini), and step 4 of `SKILL.md`, `bluf.md`, `diataxis.md`, `engineering.md` and `standards.md` stay unapproved until their full run. [Test results](tests/results.md) has the figures.

### Features

- **A published method for each document.** Diátaxis for guides, BLUF for email, the Minto Pyramid for a memo, AIDA for a landing page, and more.
- **A depth for each type.** Three depths (ultra-concise, concise, detailed). Add `style: detailed, warm` to a request to set the depth and the tone. The depth never changes the structure. [SKILL.md](skills/writing/SKILL.md) gives each type's default.
- **No invented facts.** A detail the request does not give is asked for before the draft, or marked `_[what belongs there]_` in it.
- **A check for AI tells.** [lint.py](skills/writing/lint.py) flags the phrases and patterns a script can match, and [SKILL.md](skills/writing/SKILL.md) states the ones that need a read. Both follow Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing).
- **Edits that change only what you ask.** Ask for shorter, longer or warmer and every other line stays as it is. Ask for a review and you get a list of mismatches before any rewrite. [editing.md](skills/writing/editing.md) has the rules.

Writing with the skill takes about 1.6 to 1.8 times the output tokens, and the finished document is about 45% shorter. [Token cost](tests/results.md#writing-with-the-skill-costs-more-output-tokens-and-the-saving-is-in-reading) has the figures.

### Works with

No other plugin is needed. When another skill has already set a document's structure, such as [impeccable](https://github.com/pbakaus/impeccable) for the text of an interface or [superpowers](https://github.com/obra/superpowers) for an implementation plan, Stephen keeps that structure and checks the prose.

### Docs

- [Document types](docs/document-types.md): every type the skill writes, with its method and the method's source.
- [Departures from the sources](docs/deviations.md): every place a template says more or less than its source, and why.
- [Example outputs](tests/examples.md): three scenarios written with and without the skill, with each tell marked.
- [Test results](tests/results.md): all 68 scenarios passed three attempts of three on Sonnet and 65 of 68 on Haiku in 2.0.x (2.1.0 has not had a full run yet), which model to use and the limits of the run.
- [Run the full test](tests/plan.md): the rounds that approve a section, and how each run is logged.
- [Test scenarios](tests/scenarios.md): each prompt with its rubric.
- [CLAUDE.md](CLAUDE.md): the rules for changing the skill.

## Contributing

1. Edit the rule: a phrase a script can match goes in `skills/writing/lint.py`, a tell that needs a read goes in `skills/writing/SKILL.md`, and a structure rule goes under its template in `skills/writing/methods/`.
2. Run `python3 skills/writing/lint.py --self-check`, then the scenarios of the section you changed, as [Run the full test](tests/plan.md) says.
3. For the optional Claude packaging, raise `version` in `.claude-plugin/plugin.json` and run `python3 package.py` to rebuild `dist/stephen.zip`.
4. Commit your changes. If you installed via symlink into `~/.agents/skills/writing`, edits are live right away.

## License

[MIT](LICENSE).

<sub>Last test run: 11 to 15 Dec 2026.</sub>
