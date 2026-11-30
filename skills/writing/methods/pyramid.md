# Minto Pyramid

Source: Barbara Minto, *The Pyramid Principle*, as Wikipedia's articles on Barbara Minto and the MECE principle describe it. The answer comes first. Then come the situation, the complication and the question the document answers (SCQA), and then the points that support the answer, each with its evidence. Every type in this file puts the answer first and its supporting points after it, and adds only its own parts. The white paper and the audit report have no situation, complication and question paragraph: their reader asked for the paper or the audit and knows the question.

## Contents

- Memo or report
- Proposal or business case
- White paper or long report
- Audit or review report
- Project brief
- PRD

## Memo or report

```
<Answer: the recommendation and the ask, with its date.>

<One short paragraph: the situation, the complication, then the question the document answers.>

<Supporting point, with its evidence.>
<One per point the source gives. Group the points so that no two overlap and together they cover the answer, and put them in a logical order.>
```

- The answer comes first, so the reader can stop when they have enough.
- Write the situation, the complication and the question as plain prose with no labels. State the question as a sentence; never leave it implied.
- The ask appears once, at the top. The document ends on its last supporting point, and its last sentence gives a new fact: a line such as `It is the option we recommend` restates the top, so cut it. No closing "Decision requested" section, and no risk, saving or benefit the source lacks.

A memo or a short report is the template as it stands, with no title.

## Proposal or business case

The template, with a title and the options:

```
# <What you propose>

<Answer.>

<Situation, complication, question.>

| Option | Cost | <what else the source gives> |

<Why the recommended option, from the source's facts.>
```

- Compare every option the source gives, each with its cost.
- The reason for the recommended option comes from the source's figures. Give an option no drawback or benefit the source does not state (`hiring leaves us without a forklift of our own`).

## White paper or long report

The template, with a title and one heading per supporting point:

```
# <The recommendation, as a sentence>
<Paragraph 1: the recommendation and the main figure behind it.>

## <A point, as a sentence>     (one per supporting point, grouped so that no two overlap; the evidence under each)
```

- A heading states a point (`Cycle counting needs no closure`). Never `Introduction`, `Summary`, `Background`, `Results`, `Recommendation` or `Conclusion`.
- The final paragraph holds evidence for the last point only. It never gathers the earlier points' figures.
- Use only the source's figures: no industry statistic, study, quote or saving worked out from an assumption.
- When the request gives a length, check it with `lint.py --words`, as step 4 of `SKILL.md` says. A paper at half the length asked for is not finished.

## Audit or review report (ultra-concise)

```
# <Kind> audit: <repo>, <YYYY-MM-DD>

<Verdict in one or two sentences: the worst finding, or "No critical findings.">

## High
- **<Problem in one line.>** `file:line`. <Impact.> Fix: <action>.
## Medium
## Low
(omit an empty severity)

## Verified clean
<One paragraph: what was checked and is fine.>
```

- Put the verdict first. Don't add a summary table or a subsection per finding: each finding is one bullet.
- When turning someone else's notes into a report, keep their severities. File a finding that has none under your rating and end its bullet with `(severity proposed)`.
- Give `file:line` wherever the notes or the code give one.
- Each finding gets one fix: the smallest action that removes the problem. Add no hardening the notes or the code do not call for.

## Project brief

The answer is the goal. The supporting points are the facts that bound the project.

```
# Project brief: <project>

<Answer: the goal, with today's figure when the source gives it.>

<Situation, complication, question: why the project exists, in one short paragraph.>

- Scope: <in>. Out of scope: <out>.
- Team: <name: role>
- Dates: <start, milestones, end>
- Budget: <amount>
- Success measure: <the figure that shows it worked>
- Risks: <each with what would cause it>
```

- A line the source gives nothing for is left out, except the goal and the success measure, which get a marker.
- Add no risk, milestone, role or figure the source lacks.

## PRD

The answer is the goal. The problem is the situation and the complication, and the requirements are the supporting points.

```
# PRD: <feature>

<Answer: the goal, as what a user can do once it ships.>

<Situation, complication, question: who has the problem, with the source's evidence.>

## Requirements      (- <what the feature does>, one per line)
## Out of scope
## Success measure
## Open questions
```

- A requirement says what the feature does, never how it is built: no library, schema or function name.
- Add no persona, priority, owner, date, `Last updated` line or metric the source lacks.
