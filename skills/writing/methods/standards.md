# Single-type standards

Each type here follows a standard written for that one type.

## Contents

- SOP
- Incident postmortem
- Bug report
- Slides
- Feedback or performance review
- Handover note
- UI microcopy

## SOP (EPA QA/G-6)

For a procedure that named roles must follow every time, and that leaves records (approvals, checklists, filings).

```
# <Code> <Procedure name>
| Issue | Date | Prepared by | Approved by |

## Purpose
## Scope and applicability
## Summary of procedure      (optional)
## Definitions               (optional)
## Responsibilities          (role → duty, with any qualification the source names)
## Procedure                 (numbered steps; each step: who, does what, and by when if the source says)
## Criteria and checklists   (optional)
## Records                   (form, where kept, how long)
## Quality control           (optional)
## References                (optional)
```

- Number the sections you keep, `## 1. Purpose` onwards. An optional section appears only when the source gives its content.
- Every step names a role, not a person.
- A step carries a time limit only when the source gives one.
- Every step that is a requirement says "must". Leave out "should" unless the step is truly optional.

## Incident postmortem (Google SRE, blameless)

```
# Postmortem: <system>, <what failed>, <date>

<Summary: what happened, the impact and the duration. Three sentences at most.>

## Impact
## Root causes
## Trigger           (optional)
## Resolution        (optional)
## Detection         (optional)
## Action items      (- <action>: <owner>, <date>)
## Lessons learned   (optional: what went well, what went wrong, where we got lucky)
## Timeline          (<HH:MM> <event>, in time order; the date and time zone first, when the source gives them)
## Supporting information   (optional: the dashboards and logs the source links)
```

- The summary states the duration and the impact with their figures, even though Impact repeats them.
- State each cause in full once (in Root causes), then refer to it briefly elsewhere instead of repeating the explanation in the summary, Detection and Timeline.
- Blameless: say what the release, the system or the process did. A person's name appears only as an action owner.
- These sections and no others, in this order. An optional section appears only when the source states its content.

## Bug report (Mozilla bug writing guidelines)

```
# <The fault in about 10 words, with the command or screen: the problem, not a solution>

Environment: <app version, OS, runtime>

## Steps to reproduce
1. <one command or action>
2. …

## Expected
<What should happen, with the reporter's reason if they give one.>

## Actual
<What happens: the exact output or count, and how often.>
```

- A step is one command or one action, and nothing more. Reading or counting the output is not part of a step and not a step of its own: `Run shelf list and count the rows` becomes `Run shelf list`, and Expected and Actual give the count.
- Report what was seen. Guess no cause and propose no fix unless the request gives one.

## Slides (assertion-evidence)

```
Slide 1
Title: <the recommendation and the ask, as a sentence>
Evidence: <the one visual that carries the case: what it shows, with the source's figures>

Slide 2
Title: <a full sentence that makes one claim>
Evidence: <the visual that proves the claim: what it shows, with the source's figures>
Notes: <a secondary detail, when the source gives one>
```

Plan the deck before you write it. List the source's facts, then group them under the claims they prove. Each claim with its facts is one slide, and its title is the claim. A claim with no fact under it is not a slide.

- Every slide's title is a sentence with a verb, slide 1 and the last slide included. Never a label (`Recommendation`, `The problem`, `Timeline`).
- Slide 1's title has two parts: the recommendation and the ask (`We recommend …, and we ask you to approve it from <date>`). The ask is on no other slide.
- The body of a slide is visual evidence, never a bullet list. The `Evidence:` line names one chart, table, diagram or photo and says what it shows (`Bar chart: build times by runner, 18 minutes on shared hosts and 4 minutes on local runners`). A slide has one `Evidence:` line.
- The visual shows only the source's facts, and it proves its own slide's title. Move a fact to the slide it supports. A secondary detail goes on a `Notes:` line under the slide it supports; it is not a slide of its own.
- State each figure as the source gives it, in a title as in the evidence. No figure worked out from two others (`14 minutes faster`): a slide is the one place where arithmetic on the source's figures is left out.

## Feedback or performance review (SBI: situation, behaviour, impact)

```
<One paragraph or bullet per point: the situation (when, where), what the person did, and the effect with its figure.>

Intent: <a question about what the person intended; only when the request asks for one>
Next: <the next step, tied to what the person asked for; only when the source gives a step or a wish>
```

- Describe behaviour, never character: no trait words (`proactive`, `careless`).
- State a negative point as plainly as a positive one, with its effect. Do not soften it or place it between two compliments.
- A `Next:` line appears only when the source gives a next step or says what the person asked for. It is then the last line, and it names what the person asked for (`wants to lead the on-call rotation` gives a step about on-call). When the source gives the wish and not the decision, it reads `Next: _[…]_`, with the open decision named in the marker. Never a general wish (`Keep up the good work`).

## Handover note (SBAR)

```
# Handover: <the work>, <dates of cover>, for <name>

Situation: <what is handed over, and its state today>
Background: <what is done, and where things are, with paths as the source gives them>
Assessment: <what is left and what is blocked (by whom, promised for when)>
Recommendation: <the most urgent action first, with its date and whom to chase; then what the reader may decide alone, and whom to ask first for the rest>

<Whether the writer can be reached.>
```

- The four labels stay in this order, each on its own line or with a short list under it.
- List only the tasks the source gives. A status is not a task: "the new pricing takes effect on 15 Apr" stays a status unless the source asks the reader to act on it.

## UI microcopy (Apple Human Interface Guidelines) <!-- lint-ok -->

Button labels, error messages, empty states and other text on a screen. Write only the texts asked for, one short line each, and name no format or behaviour the request lacks.

- A button or link label is a verb or a verb phrase (`Send`, `Save draft`), never `Click here` or a clever line.
- An error message says what the person can do to fix it (`Choose a password with at least 8 characters`). It blames no one and has no `Oops`.
- An empty state says what the screen is for and what the person can do next.
- Use the fewest words that are clear, and the same word for the same thing on every screen.
- Leave out `we` (`Unable to load content`, never `We're having trouble`), and `my` or `your` where the label is clear without it.
- Name the gesture the device has: `tap` on a phone, `click` on a computer.
