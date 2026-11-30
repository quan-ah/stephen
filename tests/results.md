# Test results

<sub>Last run: 30 Nov 2026, at commits `d1c94f8` to `184f42c`.</sub>

With the skill, all 74 scenarios pass three attempts of three on Sonnet, so all ten sections are approved. The last run wrote every section again, one at a time, after each template was compared with its source a second time: Sonnet wrote each scenario three times and Haiku once, with Opus as judge. Opus did not write: it costs more, and Sonnet is the model the skill is approved on. Four fixes were made on the way, and each section ran at the commit that holds its fix, so sections 1 to 4 ran at `d1c94f8`, `methods/diataxis.md` and `methods/engineering.md` at `d13bf7b`, `methods/project-files.md` at `8cd5bd3` and `cb94307`, and the last three at `184f42c`. No file of an approved section changed after its run. Without the skill, 14 scenarios were run for comparison. [Run the full test](plan.md) says how a run works, [log.md](log.md) has a row for each round, the scenarios and rubrics are in [scenarios.md](scenarios.md), and six pairs of outputs are in [examples.md](examples.md).

## How the run works

- One fresh subagent writes each attempt. It reads the prompt from a file and never sees the rubric or another attempt.
- With the skill, the subagent follows `skills/writing/SKILL.md`. Without it, the subagent is told to use no writing skill.
- `~/.claude/stephen.local.md` is treated as absent, except in S22 and S30, which name their own rules file.
- A fresh judge on Opus scores each output against every rubric line and quotes the line that decides it. `tests/check.py` searches the output for each quote, and a verdict whose quote is missing is void.
- `lint.py` runs on every output. An attempt passes when every rubric line holds and the lint reports nothing.
- A second Opus judge audits every failed output and a random share of the passed ones.

## Scenarios passed, with the skill

Sonnet is the standard: a scenario counts when all three of its attempts pass. Haiku writes each scenario once, for information. Each figure is its latest attempt on the file as this commit holds it.

| Section | Scenarios | Sonnet, 3 of 3 | Haiku, one attempt |
|---|---|---|---|
| `methods/bluf.md` | 11 | 11 | 11 |
| `methods/pyramid.md` | 6 | 6 | 6 |
| `methods/news.md` | 4 | 4 | 4 |
| `methods/aida.md` | 5 | 5 | 5 |
| `methods/diataxis.md` | 11 | 11 | 8 |
| `methods/engineering.md` | 11 | 11 | 10 |
| `methods/project-files.md` | 4 | 4 | 3 |
| `methods/standards.md` | 7 | 7 | 6 |
| `SKILL.md` | 10 | 10 | 8 |
| `editing.md` | 5 | 5 | 5 |
| Total | 74 | 74 | 66 |

The 8 outputs that failed on Haiku are in [failed-cases.md](failed-cases.md), with the 4 Sonnet attempts that failed during the last run and what closed each.

On Sonnet, 247 attempts were written in the last run and 244 passed at the first judging. Two of the failures were slips of the skill (S46, S26) and one was a fault of a rubric line (S41). A second judge failed one more attempt that the first had passed (S27), which was a fault of its rubric line too. Each was fixed, and its section was written again from round 1, or for S27 by three fresh writers, until three of three passed.

## Which model to use

- **Sonnet** is the model to write with. Every scenario passes three attempts of three on it.
- **Opus** is not needed for writing. In the run before this one it passed 73 of 74 on one attempt each, no better than Sonnet, and it costs more for each token. It is used here as the judge only.
- **Haiku** passes 66 of 74 on one attempt each. It gets the structure right and misses one fine rule of a template in about one document in nine. Read its output against the template before you send it.

## Scenarios passed, without the skill

One output per model for 14 scenarios: S1, S4, S5, S6, S8, S19, S27, S32, S39, S45, S48, S57, S90 and S94. The with-skill column counts the same model's first attempt on the same 14.

| Model | Without the skill (of 14) | With the skill (of 14) |
|---|---|---|
| Haiku | 2 (S8, S48) | 13 |
| Sonnet | 3 (S4, S32, S48) | 14 |
| Opus | 2 (S4, S48) | 13 |

S1, S5, S6, S19, S27, S39, S45, S57, S90 and S94 fail without the skill on every model. The Haiku and Sonnet figures with the skill are from the last run; the Opus row is from an earlier run. The rubric of S27 changed in the last run, so it was written again without the skill on Sonnet and Haiku, by a headless session outside this repo with the Skill tool turned off. Both failed rubric lines 1 to 3: a two-sentence description, no badges, and headings the template lacks.

## Length of the document

Across those 42 pairs of outputs, the average document fell from 226 words to 106, which is 53% fewer. By model: Haiku 50%, Sonnet 54%, Opus 55%. In 4 of the 42 pairs the output with the skill was longer.

Words in each example, from [example outputs](examples.md):

| Example | Model | Without the skill | With the skill | Fewer |
|---|---|---|---|---|
| Email chasing an unpaid invoice | Sonnet | 142 | 72 | 49% |
| Team chat message | Sonnet | 53 | 41 | 23% |
| Status page notice | Opus | 55 | 27 | 51% |
| SECURITY.md | Opus | 197 | 40 | 80% |
| CONTRIBUTING.md | Sonnet | 311 | 117 | 62% |
| Meeting notes from a transcript | Sonnet | 236 | 111 | 53% |

## Token cost

### With and without the skill

Measured on the same 42 pairs, in an earlier run, from each writer's own run log, as the average for one document. Writing with the skill costs about twice the output tokens, not fewer.

| | Without the skill | With the skill |
|---|---|---|
| Output tokens | 1,563 | 3,225 |
| Input tokens processed | 162,217 | 256,803 |
| Model calls | 4.0 | 5.5 |

- **Why it costs more:** Claude reads `SKILL.md`, one method file and `slop.md`, checks the draft and runs the lint, and each extra call reads the session's context again. Most of the input is that context, served from the cache. Output tokens include the model's reasoning and tool calls.
- **By model, output tokens:** Haiku 1,793 without and 4,512 with, Sonnet 1,670 and 3,489, Opus 1,226 and 1,673.
- **Where the saving is:** in reading. Each later read of the document, by a person or by a model that loads it, is about half the words.

### The last run

Tokens of every kind that the subagents of a section processed, cache reads included, as the workflow reported them. A section's figure covers its writers, judges and audit judges, and any round that was run twice.

| Section | Subagents | Tokens |
|---|---|---|
| `methods/bluf.md` | 44 writers, 51 judges, 7 audit judges | 4.68 million |
| `methods/pyramid.md` | 24 writers, 24 judges, 4 audit judges | 2.47 million |
| `methods/news.md` | 16 writers, 16 judges, 3 audit judges | 1.60 million |
| `methods/aida.md` | 20 writers, 20 judges, 3 audit judges | 2.06 million |
| `methods/diataxis.md` | 55 writers, 55 judges, 8 audit judges | 6.11 million |
| `methods/engineering.md` | 44 writers, 44 judges, 8 audit judges | 4.45 million |
| `methods/project-files.md` | 23 writers, 23 judges, 6 audit judges | 2.62 million |
| `methods/standards.md` | 35 writers, 35 judges, 5 audit judges | 3.52 million |
| `SKILL.md` | 40 writers, 40 judges, 8 audit judges | 4.18 million |
| `editing.md` | 20 writers, 20 judges, 3 audit judges | 2.10 million |
| Total | 321 writers, 328 judges, 55 audit judges | 33.8 million |

- **For one scenario:** about 100,000 tokens for a writer and its judge together.
- **Triggering:** 63,000 output tokens for the 20 headless runs.
- **Not measured:** a split by writer and judge, and the session that ran the test.

## Triggering (S23)

Run with the headless CLI outside this repo, with the plugin installed at the tested commit. One run per prompt on Sonnet and Haiku, each in its own scratch git project. The Opus column is from an earlier run. `Y` means the run called `stephen:writing`.

| Prompt | Should load | Haiku | Sonnet | Opus |
|---|---|---|---|---|
| Commit message | yes | Y | Y | Y |
| Implementation plan | yes, or another installed skill for plans | plans | plans | plans |
| Make this README shorter | yes | no | Y | Y |
| Email the supplier | yes | Y | Y | Y |
| Runbook | yes | Y | Y | Y |
| Complaint to the supplier | yes | no | Y | Y |
| Landing page | yes | Y | Y | Y |
| Fix the failing test | no | no | no | no |
| Explain this regex | no | no | no | no |
| Rename this variable | no | no | no | no |

- No run loaded the skill for a prompt that should not load it.
- Sonnet loaded it for all six prompts that have no other skill.
- Haiku missed two prompts in one run each. In an earlier run it loaded the skill for each of those prompts in three runs of four, so one run does not settle a prompt for Haiku.
- The plan prompt loaded `superpowers:writing-plans` on both models, which the scenario accepts.
- For the landing page, both models loaded `stephen:writing` and `ui-polish`, a skill on the test machine for interface code.

## Limits

- Opus has not written since the templates changed. Haiku's figure is one output for each scenario. The 42 pairs behind the length and the first token table are from before the templates changed.
- A section that failed in round 1 was fixed and started again from round 1. S27 alone was written again by three fresh writers after its rubric line was made clearer, and its section was not started again.
- A local rules file that another session wrote during the run was present while `methods/diataxis.md` ran. It holds one rule for website copy, and the writers that read it said it did not apply.
- The sections were run one at a time. Every output was linted with `lint.py` as this commit holds it.
- The audit covers every failed output and about 15% of the passed ones. It disagreed with the first judge twice: on S27 (Sonnet), which led to the clearer rubric line, and on S17 (Haiku), which stays counted as a failure.
- The 42 without-skill outputs of the earlier run called no skill and read no file under `skills/`. Each writer was still given this repo's `CLAUDE.md`, which names AI tells. None of the 42 has a lint hit, so the lint does not separate the two sides here; the rubric lines do. The two S27 outputs of the last run were written outside the repo.
- The without-skill run is one output per model on 14 scenarios, with no audit. The other 60 scenarios have no baseline.
- Token cost compares one writer's log with another's on 42 pairs. A subagent's context is not a user's session, so the ratio is the figure to read, not the totals.
- Haiku follows the templates less reliably than Sonnet and Opus, most of all for edits to an existing document and for a reply that must name what it did.
- Judges are models, and a borderline rubric line can be scored either way. No scores come from judges on another model than Opus.
- Triggering was run on a machine with other skills installed. Another set of installed skills can change which skill loads.
- The outputs and verdicts of the run are not in the repo. The totals here and the rows in [log.md](log.md) are what is kept.
