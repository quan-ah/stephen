# Minto Pyramid

Source: Barbara Minto, *The Pyramid Principle*, as Wikipedia's articles on Barbara Minto and the MECE principle describe it. The answer comes first. Then come the situation and the complication that raise the question the answer resolves (SCQA), and then the points that support the answer, each with its evidence. Every type in this file puts the answer first and its supporting points after it, and adds only its own parts. The white paper and the audit report have no situation and complication paragraph: their reader asked for the paper or the audit and knows the context.

## Memo or report

```
<Answer: the recommendation and the ask, with its date.>

<One short paragraph: the situation and the complication that raise the question the answer resolves.>

<Supporting point, with its evidence.>
<One per point the source gives. Group the points so that no two overlap and together they cover the answer, and put them in a logical order.>
```

- The answer comes first, so the reader can stop when they have enough.
- Write the situation and the complication as plain prose with no labels. Let them lead into the answer instead of printing a question after the recommendation.
- The ask appears once, at the top. The document ends on its last supporting point, and its last sentence gives a new fact: a line such as `It is the option we recommend` restates the top, so cut it. No closing "Decision requested" section.

A memo or a short report is the template as it stands, with no title.

A project brief is the template with a title, `# Project brief: <project>`. The answer is the goal, with today's figure when the source gives it, and the supporting points are labelled lines: `Scope: <in>. Out of scope: <out>.`, `Team: <name: role>`, `Dates:`, `Budget:`, `Success measure:` and `Risks:`, each risk with what would cause it. A line the source gives nothing for is left out, except the goal and the success measure, which get a marker.

## Proposal or business case

The template, with a title and the options:

```
# <What you propose>

<Answer.>

<Situation and complication.>

| Option | Cost | <what else the source gives> |

<Why the recommended option, from the source's facts.>
```

- Compare every option the source gives, each with its cost.
- Below the table, say why the recommended option wins, using only the figures that decide it. Don't restate a row or add a paragraph for a point the table already makes.
- The reason for the recommended option comes from the source's figures, and so does every drawback or benefit of an option.

## White paper or long report

The template, with a title and one heading per supporting point:

```
# <The recommendation, as a sentence>
<Paragraph 1: the recommendation and the main figure behind it.>

## <A point, as a sentence>     (one per supporting point, grouped so that no two overlap; the evidence under each)
```

- A heading states a point (`Regional caching cuts page loads in half`). Never `Introduction`, `Summary`, `Background`, `Results`, `Recommendation` or `Conclusion`.
- The final paragraph holds evidence for the last point only. It never gathers the earlier points' figures.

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

## PRD

The answer is the goal. The problem is the situation and the complication, and the requirements are the supporting points.

```
# PRD: <feature>

<Answer: the goal, as what a user can do once it ships.>

<Situation and complication: who has the problem, with the source's evidence.>

## Requirements      (- <what the feature does>, one per line)
## Out of scope      (optional)
## Success measure
## Open questions    (optional)
```

- A requirement says what the feature does, never how it is built: no library, schema or function name.
