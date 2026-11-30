# Engineering documents

Each type here follows a standard written for it, named in its heading.

## Contents

- Design doc or spec
- RFC
- ADR
- User story, test cases
- Docstring and comments
- Code review comment
- CHANGELOG and release notes
- Commit message
- PR description

## Design doc or spec (Design Docs at Google, detailed) <!-- lint-ok -->

```
# <System>: <change>, design

## Context and scope           (objective background facts: what is being built, and the landscape it is built in)
## Goals and non-goals
## The actual design           (an overview first, then the details)
## Alternatives considered     (each with the reason it lost)
## Cross-cutting concerns      (security, privacy, observability; only when the source gives one)
```

- These sections, with these names, in this order.
- The source sets no strict form beyond them. A fact the request gives that fits no section goes where it applies: a date or a status on one line under the title, an open question with its owner in the design part it concerns, as a sentence there with no heading of its own.

## RFC (Rust RFC template)

```
# RFC: <the proposal>

## Summary                       (one paragraph: the proposal)
## Motivation                    (the problem, with the source's figures and the use cases it gives)
## Guide-level explanation       (the change as its user meets it: each new command or behaviour, with an example)
## Reference-level explanation   (how it works inside, its corner cases, and how it makes the guide-level examples work)
## Drawbacks
## Rationale and alternatives    (each alternative with the reason it lost, and the cost of not doing this)
## Prior art
## Unresolved questions
## Future possibilities
```

- These headings as written, in this order. Leave out a section the source gives nothing for; Prior art and Future possibilities are the usual ones.
- A comment deadline the source gives goes in the Summary.
- Every figure, command and file name is the source's. Add no benchmark, risk or milestone.

## ADR (Nygard)

```
doc/arch/adr-NNN.md

# ADR N: <the decision, as a short noun phrase>
## Context         (the forces at play, with those in tension called out)
## Decision        (full sentences in the active voice: "We will …")
## Status          (proposed / accepted / superseded by ADR N)
## Consequences    (good and bad)
```

These four sections and no others, in this order. One decision per file, one or two pages long. Use the repo's own ADR folder and file names when it has them. When a decision is reversed, write a new ADR; the old one stays, with its status changed to superseded. When you do not create the file, give its path in your reply.

## User story (Connextra, Given-When-Then)

```
As a <role>, I want to <what they want to accomplish>, so that <why they want it>.

Acceptance criteria:
1. Given <state>, when <one action>, then <one result>.
2. …
```

- One criterion per rule the source gives, and one behaviour per criterion. `And` joins a second given or a second outcome of that one behaviour, never a second behaviour.
- Add no criterion for a case the source does not mention. Put that case as a question in your reply.

### Test cases (Given-When-Then)

A test plan is its cases, each written as Given-When-Then:

```
# Test cases: <feature>

Scope: <what is tested>. Out of scope: <what is not>.
Environments: <each OS and runtime version>

1. Given <the setup>, when <one action or command>, then <the expected result>.
```

- One case per case the source gives, and no other. The Scope and Environments lines appear only when the source gives them.
- The setup and the expected result stay in the source's words. Invent no sample data, exit code or message to make a case concrete. A case the source gives no action for uses the feature's own command.

## Docstring and comments (PEP 257, PEP 8)

- In Python, the docstring's first line is a command that says what the function does or returns, as a phrase that ends in a period (`Return the duration rounded …`, never `Returns …`). In another language, the first line follows that language's own convention. A longer docstring is that summary line, a blank line, then the rest: each argument on its own line, the return value, side effects, exceptions and each special case the source names.
- The lint skips comments in a source file. Check a docstring or comment by passing its text on stdin: `lint.py -`.
- A comment says why, or what the code cannot show: a trick, a unit, a limit. Never restate a line, and never repeat in a comment what the docstring already says (`# The config turns rounding off with a value of 1 or less.` under a docstring that says so).
- Leave the code as it is.

## Code review comment (Google engineering practices)

```
<Label> <the problem, with the code it is in>. <Why it matters.> <The change to make, when the source gives one.>
```

- The label says how much the comment binds. A change that must be made carries no label. `Nit:` is a minor point, `Optional:` or `Consider:` is a suggestion and `FYI:` asks for nothing in this change.
- One comment per point, with the problem and the why. For a small point the why is one clause (`an unused name reads as a bug`); take it from the source when the source gives one.
- About the code, never the author: no `you forgot`. Say what is done well only when the source says it. No extra point and no report headings.

## CHANGELOG and release notes (Keep a Changelog) <!-- lint-ok -->

`## [Unreleased]`, then `## [x.y.z] - YYYY-MM-DD` with the latest version first, each with `### Added / Changed / Deprecated / Removed / Fixed / Security`. One line per change, written as what the user notices. Leave out a change the user cannot notice, such as a refactor. A Fixed line states the new behaviour (`The report shows local time when a timezone is set`), not the bug.

Release notes are one version's entry: the same headings and the same rules, with no intro line and no closing line.

## Commit message (Chris Beams) <!-- lint-ok -->

Follow the repo's own convention when `git log` shows one. Otherwise:

```
<Imperative subject, capitalised, about 50 chars and never over 72, no period, no type prefix>

<Body wrapped at 72: what changed and why, not how. Omit it for a trivial change.>

<Issue references, when the source gives them, on the last lines.>
```

No body line is longer than 72 characters. Break lines at about 65, then count the longest one.

## PR description (Google engineering practices)

```
<First line: what the change does, as one imperative sentence that stands alone.>

<The problem it solves, and why this approach.>
<Its shortcomings, when the source gives any.>
<How it was tested, when the source says: the commands run and their result.>
```

The first line is the PR's title. Plain paragraphs, with no heading and no bold label. When the repo has a pull request template (`.github/pull_request_template.md`), fill that in instead and keep its headings. Add attribution lines as the session instructs.
