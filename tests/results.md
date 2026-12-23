# The skill passed every scenario on Sonnet in 2.0.x; 2.1.0 has a spot check only

With the skill, all 68 scenarios passed three attempts of three on Sonnet in 2.0.x; 2.1.0 has not had a full run yet. The last full run was from 11 to 15 Dec 2026, at commits `87866af` to `d8cbc9f`. It wrote every section again, one at a time, after an audit cut the skill from 1,605 lines to 1,381: Sonnet wrote each scenario three times and Haiku once, with Opus as judge. Four fixes were made on the way, and each section ran again from round 1 at the commit that holds its fix. The cut removed six scenarios with the features they tested: S22, S28, S29, S30, S90 and S91. The without-skill outputs are from the run of 30 Nov to 11 Dec 2026; no prompt they used has changed since.

For 2.1.0, ten scenarios ran once each on Gemini Neon (Medium) and were judged in fresh sessions by Claude Opus 5.5 (Medium) with every quote verified: S18, S24, S37, S56, S62, S77, S95 and S98 at `594477e`, plus S34 and S89 saved from `8342908`. All ten passed with zero lint hits (S18 is not linted, as its rubric specifies). This is a targeted spot check across the changed rules and sections, not a full run; 2.1.0 has not had a three-of-three Sonnet approval run.

For `f46b4f0`, three scenarios (S4, S27 and S99) ran once each on Gemini Neon (Medium) and were judged in fresh sessions by Claude Opus 5.5 (Medium) with quotes checked by `tests/check.py`: S4 and S27 ran on a tree that differs from `f46b4f0` only in the step 4.3 example, and S99 is the rerun on `f46b4f0`. All three passed (0 lint hits on S4 and S27; 2 allowed hits on `Enhanced` in `Enhanced Support Plan` on lines 1 and 5 of S99, both named in the reply; tokens: 0.73M first round for S4, S27 and an earlier S99 prompt since replaced, plus 0.16M for the S99 rerun). Step 4 of `SKILL.md`, `methods/bluf.md`, `methods/diataxis.md`, `methods/engineering.md` and `methods/standards.md` are spot-checked and stay unapproved until their full run.

## Sonnet passes every scenario in every section

Sonnet is the standard: a scenario counts when all three of its attempts pass. Haiku writes each scenario once, for information. Each figure is from the section's approved run, and [log.md](log.md) has a row for each round.

| Section | Commit | Scenarios | Sonnet, 3 of 3 | Haiku, one attempt |
|---|---|---|---|---|
| `methods/bluf.md` | `87866af` | 11 | 11 | 11 |
| `methods/pyramid.md` | `87866af` | 6 | 6 | 6 |
| `methods/news.md` | `87866af` | 4 | 4 | 4 |
| `methods/aida.md` | `ad37cfe` | 5 | 5 | 5 |
| `methods/diataxis.md` | `8de3682` | 11 | 11 | 11 |
| `methods/engineering.md` | `f410653` | 11 | 11 | 10 |
| `methods/project-files.md` | `d8cbc9f` | 2 | 2 | 1 |
| `methods/standards.md` | `d8cbc9f` | 7 | 7 | 7 |
| `SKILL.md` | `d8cbc9f` | 6 | 6 | 5 |
| `editing.md` | `d8cbc9f` | 5 | 5 | 5 |
| Total | | 68 | 68 | 65 |

The 3 Haiku misses are S36 (a docstring with no return value), S26 (a dropped test command) and S97 (a fact said twice). [log.md](log.md) has the row for each.

On Sonnet, four attempts failed with both judges, and each was a slip of the skill: S54 (a Vietnamese headline in the English word order), S46 (an FAQ answer that named the fields its question asked the meaning of), S69 (a nit with no reason) and S27 (a README description of three sentences). Each was fixed once, and its section was written again until three of three passed. A start of `methods/diataxis.md` was lost to a usage limit and to a cleared scratch folder; its outputs were not judged and are not counted.

## A fresh subagent writes each attempt, an Opus judge scores it and the lint checks it

[Run the full test](plan.md) says how a run works, and the scenarios and rubrics are in [scenarios.md](scenarios.md).

- One fresh subagent writes each attempt. It reads the prompt from a file and never sees the rubric or another attempt.
- With the skill, the subagent follows `skills/writing/SKILL.md`. Without it, a headless `claude -p` session outside this repo writes the document with the Skill tool turned off.
- A fresh judge on Opus scores each output against every rubric line and quotes the line that decides it. `tests/check.py` searches the output for each quote, and a verdict whose quote is missing is void.
- `lint.py` runs on every output, as its section's commit holds it. An attempt passes when every rubric line holds and the lint reports nothing.
- A second Opus judge audits every failed output and a random 15% of the passed ones. When the two disagree, a third decides. In this run the two disagreed three times, each in a round that was run again after a Sonnet fix, so no third judge was called: S93 on Sonnet and S58 on Haiku (failed by the first, passed by the second), and S14 on Haiku (passed by the first, failed by the second).

## Sonnet is the model to write with

- **Sonnet** passes every scenario three attempts of three, and the skill is approved on it.
- **Opus** is not tested. It costs more, and the skill is made for Sonnet, Haiku and cheaper models, so Opus writes no test output and these results hold no Opus figure. It is used here as the judge only.
- **Haiku** passes 65 of 68 on one attempt each. It gets the structure right and misses one fine rule of a template now and then: its 3 misses are in three sections. Read its output against the template before you send it.

## Without the skill, one scenario of 20 passes on each model

One output on each model for 20 scenarios: S1, S4, S5, S6, S7, S8, S14, S19, S24, S27, S32, S39, S41, S45, S47, S48, S57, S78, S94 and S97. Each was written in the run of 30 Nov to 11 Dec by a headless session that saw neither the skill nor this repo's `CLAUDE.md`. A second judge confirmed every verdict. The with-skill column counts the same model's first attempt on the same 20, from this run.

| Model | Without the skill (of 20) | With the skill (of 20) |
|---|---|---|
| Haiku | 1 (S7) | 19 |
| Sonnet | 1 (S7) | 20 |

- **What fails without the skill:** the document's structure. A quick guide that tours every command, a handover note with none of the four SBAR labels, a design doc with its own section names, slides of bullet lists under topic titles, a landing page with its install command at the top and again at the end, meeting notes that retell who said what.
- **What the lint finds without the skill:** in that run, 13 of the 42 outputs, S90's two included, had a hit, such as an unfilled `[Your name]` or a bold label above a heading. Sonnet's S48 passes every rubric line and fails on its lint hit.

## The document is shorter with the skill, on average

In the run of 30 Nov to 11 Dec, across its 21 pairs, the document with the skill was shorter by 45% on Sonnet and by 43% on Haiku, as the average for each model. Two were not shorter: Sonnet's design doc (S24) had 204 words with the skill and 164 without, and Haiku's social post (S5) had 107 with and 104 without.

[examples.md](examples.md) holds three pairs of outputs, with the skill from this run. Words in each, by `wc -w`:

| Example | Model | Without the skill | With the skill | Fewer |
|---|---|---|---|---|
| Email chasing an unpaid invoice | Sonnet | 170 | 74 | 56% |
| Handover note | Sonnet | 161 | 114 | 29% |
| Meeting notes from a transcript | Sonnet | 251 | 106 | 58% |

## Writing with the skill costs more output tokens, and the saving is in reading

Output tokens of one writer, as the average for one document, from the run of 30 Nov to 11 Dec, on the 19 of its 21 pairs whose writer logs could be matched (all but S24 and S32).

| | Without the skill | With the skill |
|---|---|---|
| Output tokens, Haiku | 2,348 | 4,249 |
| Output tokens, Sonnet | 2,626 | 4,170 |

- **Why it costs more:** in the 2.0.x run, Claude read `SKILL.md`, one method file and a separate tells list, checked the draft and ran the lint. Output tokens include the model's reasoning and tool calls.
- **Where the saving is:** in reading. Each later read of the document, by a person or by a model that loads it, is about half the words.

## The run's subagents processed 35.4 million tokens

Tokens of every kind that the subagents of a section processed, cache reads included, as the workflow reported them. A section's figure covers its writers, judges and audit judges, and every round that was run again after a fix.

| Section | Subagents | Tokens |
|---|---|---|
| `methods/bluf.md` | 95 | 3.91 million |
| `methods/pyramid.md` | 52 | 2.19 million |
| `methods/news.md` | 35 | 1.41 million |
| `methods/aida.md` | 53 | 2.25 million |
| `methods/diataxis.md` | 251, with the lost start | 9.74 million |
| `methods/engineering.md` | 193 | 8.06 million |
| `methods/project-files.md` | 24 | 1.14 million |
| `methods/standards.md` | 60 | 2.54 million |
| `SKILL.md` | 53 | 2.26 million |
| `editing.md` | 43 | 1.91 million |
| Total | 859 | 35.4 million |

- **Not run again:** the without-skill outputs, whose prompts did not change. Their cost is in the run of 30 Nov to 11 Dec: 100,856 output tokens for the 42 headless writers and 3.03 million for their judges.
- **Triggering:** 3.11 million for the 20 headless runs, of which 38,638 were output.
- **Not measured:** the session that ran the test.

## Sonnet loads the skill more often than Haiku does

S23 ran on 15 Dec 2026 with the headless CLI outside this repo, with the plugin read from this repo's folder at version 2.0.0. It made one run per prompt on Sonnet and Haiku, each in its own scratch git project, with the Gmail, artifacts, Docs and Figma connectors turned off so that no run could send or publish anything. `Y` means the run called `stephen:writing`.

| Prompt | Should load | Haiku | Sonnet |
|---|---|---|---|
| Commit message | yes | Y | Y |
| Implementation plan | yes, or another installed skill for plans | plans | plans |
| Make this README shorter | yes | no | Y |
| Email the supplier | yes | Y | Y |
| Runbook | yes | Y | Y |
| Complaint to the supplier | yes | no | Y |
| Landing page | yes | `ui-polish`, then Y | `ui-polish` |
| Fix the failing test | no | no | no |
| Explain this regex | no | no | no |
| Rename this variable | no | no | no |

- No run loaded the skill for a prompt that should not load it. Sonnet loaded `superpowers:systematic-debugging` for the failing test.
- Sonnet loaded it for five of the six prompts that have no other skill, as in the run before. For the landing page it loaded `ui-polish`, a skill on the test machine for interface code that the machine's own `CLAUDE.md` names for landing pages.
- Haiku loaded it for four of the seven prompts, the landing page included, after `ui-polish`. In the run before, it loaded it for the commit message only, so one run does not settle a prompt for Haiku.
- The plan prompt loaded `superpowers:writing-plans` on both models, which the scenario accepts.
- The 20 runs processed 3.11 million tokens, of which 38,638 were output.
- On 22 Dec 2026, S23 also ran once per prompt in fresh `agy` sessions on Gemini Neon (Medium) without Claude Code, before the edits in `f46b4f0` (the skill description did not change). It loaded `SKILL.md` on all 6 prompts with no other skill (commit, README shorter, email, runbook, complaint, landing page), loaded `brainstorming` and `writing-plans` on the plan prompt (accepted), and loaded nothing on the 3 non-writing prompts (10 of 10, 0.77M tokens, 16,454 output).

## The run has these limits

- The skill is tested on Sonnet and Haiku only, and Haiku's figure is one output for each scenario.
- The without-skill outputs are from the run before this one. That run is one output per model on 20 scenarios; the other 48 have no baseline.
- The token comparison sets a subagent writer with the skill against a headless session without it. The two start from different contexts, so the ratio is the figure to read, not the totals.
- Judges are models, and a borderline rubric line can be scored either way. No scores come from judges on another model than Opus.
- Triggering was run on a machine with other skills installed and its own `CLAUDE.md`. Another set of installed skills can change which skill loads.
- The outputs and verdicts of the run are not in the repo. The totals here and the rows in [log.md](log.md) are what is kept.
