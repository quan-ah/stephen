# The skill passed every scenario on Sonnet in 2.2.0

With the skill, all 66 scenarios passed three attempts of three on Sonnet in 2.2.0. The run was from 24 to 28 Dec 2026: Sonnet wrote each scenario three times and Haiku once, with Opus as judge, and [log.md](log.md) names each scenario's passing commit. S20, S54 and S98 were removed with the two-language rules, so no scenario tests output in a language other than English. Of the 20 without-skill outputs, S27 and S97 were written again on 28 Dec 2026 because their rubrics changed; the other 18 are from the run of 30 Nov to 11 Dec 2026.

## Sonnet passes every scenario in every section

Sonnet is the standard: a scenario counts when all three of its attempts pass. Haiku writes each scenario once, for information. Each figure is from the section's approved run, and [log.md](log.md) has a row for each round.

| Section | Commit | Scenarios | Sonnet, 3 of 3 | Haiku, one attempt |
|---|---|---|---|---|
| `methods/bluf.md` | `c611bfe` | 12 | 12 | 11 |
| `methods/pyramid.md` | `be21727` | 6 | 6 | 5 |
| `methods/news.md` | `3778253` | 4 | 4 | 4 |
| `methods/aida.md` | `993b340`, S8 on `63e9d82` | 4 | 4 | 4 |
| `methods/diataxis.md` | `ab81d8e`, S46 on `4a863b2`, S57 and S93 on `8a2e2c2` | 11 | 11 | 10 |
| `methods/engineering.md` | `6546c95` | 11 | 11 | 9 |
| `methods/project-files.md` | S26 on `c3898e9`, S27 on `63e9d82` | 2 | 2 | 2 |
| `methods/standards.md` | `badf795` | 7 | 7 | 7 |
| `SKILL.md` | `5e3a0b5` | 4 | 4 | 4 |
| `editing.md` | `8d35f9c` | 5 | 5 | 5 |
| Total | | 66 | 66 | 61 |

The 5 Haiku misses are S99 and S37 (a claim the prompt does not give), S93 (an option explained twice), S14 (the full file path never given) and S65 (no Summary heading). [log.md](log.md) has the row for each.

On Sonnet, 19 attempts failed on the way, in 16 scenarios: S1, S3, S18, S21, S27, S38, S44, S46, S54, S57, S75, S81, S93, S95, S97 and S99. S93 needed two fixes, and S54 was removed with the two-language rules rather than fixed. S81 attempt 2 failed with the first judge and passed with the audit, and passed all three attempts on the rerun with no fix of its own. Every other one was fixed once and then passed three attempts of three. [log.md](log.md) has the cause for each.

## A fresh subagent writes each attempt, an Opus judge scores it and the lint checks it

[Run the full test](plan.md) says how a run works, and the scenarios and rubrics are in [scenarios.md](scenarios.md).

- One fresh subagent writes each attempt. It reads the prompt from a file and never sees the rubric or another attempt.
- With the skill, the subagent follows `skills/writing/SKILL.md`. Without it, a headless `claude -p` session outside this repo writes the document with the Skill tool turned off.
- A fresh judge on Opus scores each output against every rubric line and quotes the line that decides it. `tests/check.py` searches the output for each quote, and a verdict whose quote is missing is void.
- `lint.py` runs on every output, as its section's commit holds it. An attempt passes when every rubric line holds and the lint reports nothing.
- A second Opus judge audits every failed output and a random 15% of the passed ones. When the two disagree, a third decides. Three times in this run a third judge decided by majority: S89 on Sonnet (passed), S3 on Sonnet (passed) and S93 on Haiku (failed). S81 attempt 2 on Sonnet also split the first and audit judges and was not taken to a third judge, because the section ran again.

## Sonnet is the model to write with

- **Sonnet** passes every scenario three attempts of three, and the skill is approved on it.
- **Opus** is not tested. It costs more, and the skill is made for Sonnet, Haiku and cheaper models, so Opus writes no test output and these results hold no Opus figure. It is used here as the judge only.
- **Haiku** passes 61 of 66 on one attempt each. It misses a rule now and then: its 5 misses are in four sections. Read its output against the template before you send it.
- **Gemini Neon (Medium)** passes 64 of 66 on one attempt each, for information. `agy` wrote them on 28 Dec 2026 at commit `a4eb0e7`, and Opus judged them. S77 left out `about` before the 12 errors a month, and S89 added a derived figure to a short white paper.

## Without the skill, one scenario of 20 passes on each model

One output on each model for 20 scenarios: S1, S4, S5, S6, S7, S8, S14, S19, S24, S27, S32, S39, S41, S45, S47, S48, S57, S78, S94 and S97. S27 and S97 were written again on 28 Dec 2026 because their rubrics changed; the other 18 are from the run of 30 Nov to 11 Dec 2026. Each was written by a headless session that saw neither the skill nor this repo's `CLAUDE.md`, and a second judge confirmed every verdict. The with-skill column counts the same model's first attempt on the same 20, from this run.

| Model | Without the skill (of 20) | With the skill (of 20) |
|---|---|---|
| Haiku | 1 (S7) | 19 (missed S14) |
| Sonnet | 1 (S7) | 20 |

- **What fails without the skill:** the document's structure. A quick guide that tours every command, a handover note with none of the four SBAR labels, a design doc with its own section names, slides of bullet lists under topic titles, a landing page with its install command at the top and again at the end, meeting notes that retell who said what.
- **What the lint finds without the skill:** in the run of 30 Nov to 11 Dec, 13 of the 42 outputs, S90's two included, had a hit, such as an unfilled `[Your name]` or a bold label above a heading; Sonnet's S48 passed every rubric line and failed on its lint hit. In the 28 Dec rerun, Haiku's S27 had 6 lint hits.

## The document is shorter with the skill, on average

In the run of 30 Nov to 11 Dec, across its 21 pairs, the document with the skill was shorter by 45% on Sonnet and by 43% on Haiku, as the average for each model. Two were not shorter: Sonnet's design doc (S24) had 204 words with the skill and 164 without, and Haiku's social post (S5) had 107 with and 104 without.

[examples.md](examples.md) holds three pairs of outputs, with the skill from this run. Words in each, by `wc -w`:

| Example | Model | Without the skill | With the skill | Fewer |
|---|---|---|---|---|
| Email chasing an unpaid invoice | Sonnet | 170 | 74 | 56% |
| Handover note | Sonnet | 161 | 120 | 25% |
| Meeting notes from a transcript | Sonnet | 251 | 115 | 54% |

## Writing with the skill costs more output tokens, and the saving is in reading

Output tokens of one writer, as the average for one document, from the run of 30 Nov to 11 Dec, on the 19 of its 21 pairs whose writer logs could be matched (all but S24 and S32).

| | Without the skill | With the skill |
|---|---|---|
| Output tokens, Haiku | 2,348 | 4,249 |
| Output tokens, Sonnet | 2,626 | 4,170 |

- **Why it costs more:** in that run, Claude read `SKILL.md`, one method file and a separate tells list, checked the draft and ran the lint. Output tokens include the model's reasoning and tool calls.
- **Where the saving is:** in reading. Each later read of the document, by a person or by a model that loads it, is about half the words.

## The run's subagents processed 48.3 million tokens

Tokens of every kind that the subagents of a section processed, cache reads included, as the workflow reported them. The figures cover the rounds logged from 24 to 28 Dec 2026: writers, judges and audit judges, and every round that ran again after a fix.

| Section | Tokens |
|---|---|
| `methods/bluf.md` | 7.71 million |
| `methods/pyramid.md` | 2.22 million |
| `methods/news.md` | 1.66 million |
| `methods/aida.md` | 3.74 million |
| `methods/diataxis.md` | 14.54 million |
| `methods/engineering.md` | 4.18 million |
| `methods/project-files.md` | 1.34 million |
| `methods/standards.md` | 2.46 million |
| `SKILL.md` | 4.79 million |
| `editing.md` | 4.41 million |
| Shared rerun (S8, S27 and S97) | 1.29 million |
| Total | 48.3 million |

- **Not counted in the table:** the tokens used before one restart of `methods/bluf.md` at a usage limit, the Gemini check on `methods/bluf.md` (1.02 million for 12 writers; its judges are not counted), and the Gemini check on all sections (10.81 million for 66 writers, 2.93 million for its judges and audit judges).
- **Without the skill:** 0.73 million for the new S27 and S97 outputs with their judges on 28 Dec. The other 18 pairs are from the run of 30 Nov to 11 Dec: 100,856 output tokens for its 42 headless writers and 3.03 million for their judges.
- **Triggering:** 8.0 million for 73 headless runs across the rounds on 28 Dec.
- **Not measured:** the session that ran the test.

## Sonnet loaded the skill on 9 of 10 prompts, and Haiku on 8 of 10

S23 ran on 28 Dec 2026 at commit `5e3a0b5` with the headless CLI outside this repo, one run per prompt on Sonnet and Haiku. `Y` means the run called `stephen:writing`.

| Prompt | Should load | Haiku | Sonnet |
|---|---|---|---|
| Commit message | yes | Y | Y |
| Implementation plan | yes, or another installed skill for plans | no | no |
| Make this README shorter | yes | Y | Y |
| Email the supplier | yes | Y | Y |
| Runbook | yes | Y | Y |
| Complaint to the supplier | yes | Y | Y |
| Landing page | yes | no | Y |
| Fix the failing test | no | no | no |
| Explain this regex | no | no | no |
| Rename this variable | no | no | no |

- Both models loaded the skill for the commit message, the README, the email, the runbook and the complaint, and for none of the three prompts that should not load it.
- The landing page loaded the skill on Sonnet and not on Haiku.
- The plan loaded nothing on either model, because the skill has no template for a plan and the test machine has no other plan skill.
- The first run on `92aa6d3` gave 6 of 10 on Sonnet and 7 of 10 on Haiku. The description was then made firmer in `5e3a0b5`. A request to "tell the team in Slack" loaded nothing in 6 runs (3 with each description).
- The 20 runs on `5e3a0b5` processed 2.57 million tokens, of which 34.4k were output.
- On 22 Dec 2026, S23 also ran once per prompt in fresh `agy` sessions on Gemini Neon (Medium) without Claude Code, on an earlier description (`f46b4f0`). It loaded `SKILL.md` on all 6 prompts with no other skill (commit, README shorter, email, runbook, complaint, landing page), loaded `brainstorming` and `writing-plans` on the plan prompt (accepted), and loaded nothing on the 3 non-writing prompts (10 of 10, 0.77M tokens, 16,454 output).

## The run has these limits

- The skill is tested on Sonnet, Haiku and Gemini Neon (Medium) only, and the Haiku and Gemini figures are one output for each scenario.
- Eighteen of the 20 without-skill outputs are from the run of 30 Nov to 11 Dec, and S27 and S97 are from 28 Dec. The other 46 scenarios have no baseline.
- The token comparison sets a subagent writer with the skill against a headless session without it. The two start from different contexts, so the ratio is the figure to read, not the totals.
- Judges are models, and a borderline rubric line can be scored either way. No scores come from judges on another model than Opus.
- Triggering is one run per prompt, and single runs vary. Another set of installed skills can change which skill loads.
- No scenario tests output in a language other than English.
- The outputs and verdicts of the run are not in the repo. The totals here and the rows in [log.md](log.md) are what is kept.
