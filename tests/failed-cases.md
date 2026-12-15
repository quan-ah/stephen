# No scenario fails on Sonnet with the skill

Sonnet is the standard, and all 68 scenarios pass all three attempts on it. The last run was from 11 to 15 Dec 2026. [results.md](results.md) has the totals and [log.md](log.md) has each round.

## Both judges failed 4 Sonnet attempts during the run

Each failure was closed before its section was approved, and the section was written again from round 1. Each was a slip of the skill, and each scenario passed three attempts of three after one fix.

| Scenario | What failed | What closed it |
|---|---|---|
| S54 two languages, attempt 1 | The Vietnamese headline `Biết giờ làm đã đi đâu, không cần rời terminal` keeps the English headline's words in their order. | `methods/aida.md`: the read-alone check of the second block starts at the headline. |
| S46 FAQ, attempt 2 | The question asked what the booking fields mean, and the answer's first sentence only named them: `The **New booking** panel has a **Title**, an **Ends at** and a **Guests** field.` | `methods/diataxis.md`: a list answer's question asks for the list. |
| S69 code review comment, attempt 3 | A `Nit:` comment names the unused loop variable and the change, and gives no reason. | `methods/engineering.md`: every comment gives the why, a nit included. |
| S27 README, attempt 1 | Two sentences on how the checker works sit under the one-sentence description. | `methods/project-files.md`: at most one more sentence under the description. |

## Haiku failed 3 outputs

Haiku writes each scenario once, for information. A second judge confirmed each failure.

| Scenario | What failed |
|---|---|
| S36 docstring and comments | The docstring states no return value, and no comment explains the half-up rounding step. |
| S26 CLAUDE.md cleanup | The test command is dropped instead of corrected. |
| S97 the user asks for a tell | The desire step names the one-command upgrade, and the next line gives the command again. |

S36 also failed on Haiku in the round before its section's fix, so it has failed on both Haiku attempts of this run.

## The failed cases are all a template's finer rules

In each case the structure is right and one rule of the template is missed. No output of this run failed on structure, and the lint reported no hit on any judged output.
