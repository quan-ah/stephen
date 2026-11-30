# No scenario fails on Sonnet with the skill

Sonnet is the standard, and all 74 scenarios pass all three attempts on it. The last run was from 30 Nov to 11 Dec 2026. [results.md](results.md) has the totals and [log.md](log.md) has each round.

## The first judge failed 7 of 365 Sonnet attempts during the run

Each failure was closed before its section was approved, and the section was written again from round 1.

| Scenario | What failed | Whose fault | What closed it |
|---|---|---|---|
| S12 status report, attempt 1 | The status was `Amber-Red (proposed)`, one of the source's five colours, and the rubric allowed only Amber or Red. | The rubric | Line 1 now passes Amber, Amber-Red and Red. |
| S37 proposal, attempt 3 | It said hiring `leaves us without a forklift of our own when the hire ends`, a drawback the request does not give. | The skill | `methods/pyramid.md`: give an option no drawback or benefit the source does not state. |
| S36 docstring, attempt 1 | The comment `# The config turns rounding off with a value of 1 or less.` said again what the docstring above it says. | The skill | `methods/engineering.md`: a comment never repeats what the docstring says. |
| S24 design doc, attempt 2 | The open question sat under a `### Open question` heading inside the design section. The second judge passed it and a third failed it. | The skill | `methods/engineering.md` and rubric line 3: the open question is a sentence with no heading of its own. |
| S33 bug report, attempt 3 | Step 4 read `Count the entries in october.csv, then run tick week.`: two actions. | The skill | `methods/standards.md`: a step with two actions is two steps. |
| S33 bug report, attempt 2 | After that fix, step 5 read `Run tick week and count its entries.` The second judge passed it and a third failed it. | The skill | Second fix in `methods/standards.md`: reading or counting the output is no part of a step. All three attempts then passed. |
| S28 project dial, attempt 1 | Under an ultra-concise project dial, step 3 had a second line, `You will see: **Today**, with the 4 rooms as columns.` | The skill | `SKILL.md`: at ultra-concise, a step and its result share one line. |

## Haiku failed 9 outputs

Haiku writes each scenario once, for information. A second judge confirmed each failure, except S11, which it passed.

| Scenario | What failed | The line that decides it |
|---|---|---|
| S39 staff announcement | The opening gives the move and its date; what the reader must do by when comes only in the list. | `The office moves from 12 Le Loi to Floor 5, 88 Nguyen Hue, on Monday 11 Jan 2027. Crates arrive on Wednesday 6 Jan.` |
| S11 memo | The opening paragraph has a situation and a question and no complication. | `The warehouse team of four spends about 40 minutes each morning compiling the daily stock report from three spreadsheets.` |
| S73 project brief | The lint reports the title as Title Case. Its only capitals are the names Excel and Stockroom, so the hit is a false positive of the lint. | `# Project brief: move the daily stock report from Excel to Stockroom` <!-- lint-ok --> |
| S77 case study | The before figures are in the second paragraph, not the first. | `Sao Mai Foods, a food distributor with 3 warehouses, now has its daily stock report ready by 08:00 with no manual work.` |
| S3 staff guide | Signing in is split over two steps, and one of them holds two entries. | `2. Type your work email address and your password.` |
| S57 docs index | The five links sit in one flat list, with no group headings. | `- [Quick guide](quick-guide.md): a tutorial with one path from start to a first result.` |
| S14 ADR | It gives no path for the ADR file. | `Its path there is unknown.` |
| S41 handover note | The Recommendation leaves out the 2 Dec date. | `Recommendation: Chase Ms. Lan for the cost-centre codes first.` |
| S95 make a document longer | It moves the config and development paragraphs up under new headings. The second judge also failed an added fact. | `### Configuration` |

S3 and S14 have failed on every Haiku attempt so far. S17, S19, S21, S26, S46 and S58 failed in the run before this one and passed in this one, so one attempt does not settle a scenario for Haiku.

## The failed cases fall into three kinds

- **A template's finer rules:** S3, S11, S14, S39, S41 and S77. The structure is right and one rule of the template is missed.
- **A template's structure:** S57 and S95. The docs index has no groups, and the longer README changes the order of the source's paragraphs.
- **A lint false positive:** S73. A sentence-case title that holds two product names is read as Title Case.
