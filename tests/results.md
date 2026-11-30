# Test results

<sub>Last run: 30 Nov 2026, on the skill as it stood before the last edit.</sub>

The skill was edited after this run, when each template was compared with its source again. Every section's approval is withdrawn until that section runs again; the last row of [the test log](log.md) says so.

With the skill, all 74 scenarios pass three attempts of three on Sonnet, so all ten sections are approved. The last run wrote seven sections again on Sonnet, after their templates were changed to follow their sources: 54 scenarios, with Opus as judge. `editing.md` was run again on Sonnet as well, because its scenarios edit documents whose templates changed. Haiku then wrote all 74 scenarios once. Opus did not write: it costs more, and Sonnet is the model the skill is approved on. `methods/bluf.md` and `methods/news.md` have not changed and keep their Sonnet results. Without the skill, 14 scenarios were run for comparison. [Run the full test](plan.md) says how a run works, [log.md](log.md) has a row for each round, the scenarios and rubrics are in [scenarios.md](scenarios.md), and five pairs of outputs are in [examples.md](examples.md).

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
| `methods/bluf.md` | 11 | 11 | 10 |
| `methods/pyramid.md` | 6 | 6 | 4 |
| `methods/news.md` | 4 | 4 | 3 |
| `methods/aida.md` | 5 | 5 | 5 |
| `methods/diataxis.md` | 11 | 11 | 9 |
| `methods/engineering.md` | 11 | 11 | 10 |
| `methods/project-files.md` | 4 | 4 | 3 |
| `methods/standards.md` | 7 | 7 | 7 |
| `SKILL.md` | 10 | 10 | 9 |
| `editing.md` | 5 | 5 | 5 |
| Total | 74 | 74 | 65 |

The 9 outputs that failed on Haiku are in [failed-cases.md](failed-cases.md), with the 10 Sonnet attempts that failed during the last run and what closed each.

On Sonnet, 326 attempts were written in the last run and 316 passed at the first judging. Three of the ten failures were faults of the test (S58, S26, S18) and seven were slips of the skill (S97, S75, S32, S46, S56 and S18 twice). Each was fixed and written again by fresh writers until three of three passed.

## Which model to use

- **Sonnet** is the model to write with. Every scenario passes three attempts of three on it.
- **Opus** is not needed for writing. In the run before this one it passed 73 of 74 on one attempt each, no better than Sonnet, and it costs more for each token. It is used here as the judge only.
- **Haiku** passes 65 of 74 on one attempt each, at about the same token count as Sonnet. It gets the structure right and misses one fine rule of a template in about one document in eight. Read its output against the template before you send it.

## Scenarios passed, without the skill

One output per model for 14 scenarios: S1, S4, S5, S6, S8, S19, S27, S32, S39, S45, S48, S57, S90 and S94. The with-skill column counts the same model's first attempt on the same 14.

| Model | Without the skill (of 14) | With the skill (of 14) |
|---|---|---|
| Haiku | 2 (S8, S48) | 12 |
| Sonnet | 3 (S4, S32, S48) | 14 |
| Opus | 2 (S4, S48) | 13 |

S1, S5, S6, S19, S27, S39, S45, S57, S90 and S94 fail without the skill on every model. The rubrics of S27 and S90 changed in the last run, so both were written again without the skill on Sonnet, and both failed again. Haiku and Opus were not run again on them.

## Length of the document

Across those 42 pairs of outputs, the average document fell from 226 words to 106, which is 53% fewer. By model: Haiku 50%, Sonnet 54%, Opus 55%. In 4 of the 42 pairs the output with the skill was longer.

Words in each example, from [example outputs](examples.md):

| Example | Model | Without the skill | With the skill | Fewer |
|---|---|---|---|---|
| Email chasing an unpaid invoice | Sonnet | 142 | 74 | 48% |
| Team chat message | Sonnet | 53 | 40 | 25% |
| Status page notice | Opus | 55 | 27 | 51% |
| SECURITY.md | Opus | 197 | 40 | 80% |
| CONTRIBUTING.md | Sonnet | 311 | 90 | 71% |
| Meeting notes from a transcript | Sonnet | 236 | 128 | 46% |

## Token cost

### With and without the skill

Measured on the same 42 pairs, from each writer's own run log, as the average for one document. Writing with the skill costs about twice the output tokens, not fewer.

| | Without the skill | With the skill |
|---|---|---|
| Output tokens | 1,563 | 3,225 |
| Input tokens processed | 162,217 | 256,803 |
| Model calls | 4.0 | 5.5 |

- **Why it costs more:** Claude reads `SKILL.md`, one method file and `slop.md`, checks the draft and runs the lint, and each extra call reads the session's context again. Most of the input is that context, served from the cache. Output tokens include the model's reasoning and tool calls.
- **By model, output tokens:** Haiku 1,793 without and 4,512 with, Sonnet 1,670 and 3,489, Opus 1,226 and 1,673.
- **Where the saving is:** in reading. Each later read of the document, by a person or by a model that loads it, is about half the words.

### The last run

From each subagent's own run log. Input counts every token a call processed, cache reads included.

| Subagent | Model | Runs | Model calls, average | Input tokens, average | Output tokens, average | Input tokens, total | Output tokens, total |
|---|---|---|---|---|---|---|---|
| Writer, with the skill | Sonnet | 326 | 6.1 | 299,741 | 4,625 | 97.7 million | 1,507,908 |
| Writer, with the skill | Haiku | 108 | 5.8 | 278,553 | 4,021 | 30.1 million | 434,297 |
| Writer, without the skill | Sonnet | 2 | 6.0 | 246,794 | 3,576 | 0.5 million | 7,151 |
| Judge | Opus | 436 | 3.4 | 137,993 | 1,162 | 60.2 million | 506,519 |
| Second judge, audit | Opus | 73 | 3.5 | 139,235 | 1,204 | 10.2 million | 87,861 |

- **By section, writer output tokens:** `methods/engineering.md` is the cheapest at about 2,600 and `methods/project-files.md` the dearest at about 5,300, because its writers read the fixture project. [log.md](log.md) has the figure for each round.
- **Not measured:** the ten triggering runs, and the session that ran the test.

## Triggering (S23)

Run with the headless CLI from a scratch git project outside this repo, with the plugin installed. One run per prompt and model, and three more on Haiku for the four prompts it missed. The Sonnet column is the last run, on the plugin as this commit holds it; Haiku and Opus were not run again. `Y` means the run called `stephen:writing`.

| Prompt | Should load | Haiku | Sonnet | Opus |
|---|---|---|---|---|
| Commit message | yes | Y | Y | Y |
| Implementation plan | yes, or another installed skill for plans | plans | plans | plans |
| Make this README shorter | yes | 3 of 4 | Y | Y |
| Email the supplier | yes | 2 of 4 | Y | Y |
| Runbook | yes | Y | Y | Y |
| Complaint to the supplier | yes | 3 of 4 | Y | Y |
| Landing page | yes | 2 of 4 | Y | Y |
| Fix the failing test | no | no | no | no |
| Explain this regex | no | no | no | no |
| Rename this variable | no | no | no | no |

- No run loaded the skill for a prompt that should not load it.
- Sonnet and Opus loaded it for all six prompts that have no other skill.
- Haiku loads it unevenly: each of the four prompts it missed loads the skill in two or three runs of four.
- The plan prompt loaded `superpowers:writing-plans` on every model, which the scenario accepts.
- For the landing page, the models loaded both `stephen:writing` and `ui-polish`, a skill on the test machine for interface code.

## Limits

- Opus has not written since the templates changed. Haiku's figure is one output for each scenario, its latest. Where a file changed after Haiku first wrote it, Haiku wrote that section again, so the 108 Haiku runs in the token table cover 74 scenarios. The 42 pairs behind the length and the first token table are from before it too.
- In the last run a failed scenario was written again alone, by three fresh writers, and its section was not started again, except `methods/aida.md`, which was. The audit of one section ran beside the first round of the next.
- The sections were run one at a time. Every output was linted with `lint.py` as this commit holds it.
- The audit confirmed every verdict it re-judged, but it covers about 15% of the passed outputs. For `methods/project-files.md` the random draw left the Haiku passes out.
- The without-skill writers called no skill and read no file under `skills/`. Each was still given this repo's `CLAUDE.md`, which names AI tells, as every subagent in this repo is. None of the 42 outputs has a lint hit, so the lint does not separate the two sides here; the rubric lines do.
- The without-skill run is one output per model on 14 scenarios, with no audit. The other 60 scenarios have no baseline.
- Token cost compares one writer's log with another's on 42 pairs. A subagent's context is not a user's session, so the ratio is the figure to read, not the totals.
- Haiku follows the templates less reliably than Sonnet and Opus, most of all for edits to an existing document and for a reply that must name what it did.
- Judges are models, and a borderline rubric line can be scored either way. No scores come from judges on another model than Opus.
- Triggering was run on a machine with other skills installed. Another set of installed skills can change which skill loads.
- The outputs and verdicts of the run are not in the repo. The totals here and the rows in [log.md](log.md) are what is kept.
