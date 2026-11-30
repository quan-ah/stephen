# Where the skill departs from its sources

<sub>Checked on 30 Nov 2026, against the skill as this commit holds it.</sub>

Each template in `skills/writing/methods/` follows a published source, listed in [document types](document-types.md). This page lists every place a template says more than its source, or less, and why. A departure is kept only when a test scenario needs it or when the output is plain text and the source assumes something else.

## Rules the source does not state

| File | Template | What the skill says | What the source says | Why it is kept |
|---|---|---|---|---|
| `aida.md` | All AIDA copy | Each fact is said once. A slot that could only repeat a fact is left out. | AIDA has four steps: attention, interest, desire, action. | A post from one fact filled interest and desire with the same fact twice (S97). A one-fact post can now skip a step. |
| `aida.md` | Product description | How to buy is given only when the request says how. | The action step asks the reader to act. | A writer invented `Buy it in our online shop` (S75). The action step can now be a price and a warranty alone. |
| `standards.md` | Slides | One `Evidence:` line names a visual and says what it shows. | Assertion-evidence puts the visual itself on the slide. | The skill writes text, so it describes the visual for whoever builds the slide. |
| `standards.md` | Feedback | An optional `Next:` line, only when the request gives a step or a wish. | SBI ends at impact. | Feedback requests often carry a next step, and it needs one place to go (S48). |
| `project-files.md` | README | What goes in each section: a configuration table under Installation, operations commands under Usage, and the badge rules. | Make a README names the sections and suggests Shields for badges. | The section names alone do not say where a project's variables and commands go (S27). |
| `project-files.md` | README | The first Usage example follows the Diátaxis tutorial rules. | Make a README asks for examples and says no more. | It keeps the example one a new reader can run. Two methods meet in one section here. |
| `project-files.md` | CONTRIBUTING | The sections are Report a bug, Set up, Run the tests and Send a change. | GitHub's guide lists bug reports, feature suggestions, set-up and tests. | Feature suggestions are left out and Send a change is added, because a contributor's last step is the change itself (S90). |
| `engineering.md` | Design doc | A date or status goes under the title, and an open question goes in the design part it concerns. | The form is free beyond the named sections. | A fact from the request needs a place, or it is dropped or gets a heading of its own (S24). |
| `engineering.md` | RFC | A comment deadline goes in the Summary. The four header lines are left out. | The Rust template has a feature name, start date, RFC PR and issue, and no deadline. | The header lines belong to Rust's own process. A deadline is common in a request and needs a place (S65). |
| `engineering.md` | PR description | An optional line on how the change was tested. | Google's guide asks for what changed and why. | A request often says how the change was tested, and that fact needs a place (S16). The line appears only then. |
| `engineering.md` | Code review comment | What is done well is said only when the request says it. | Google's guide encourages telling the author what they did well. | A writer with no such fact invents praise (S69). |
| `engineering.md` | Commit message | No type prefix on the subject. | Chris Beams gives seven rules and none is about prefixes. | A prefix such as `feat:` belongs to another convention. The rule gives way when `git log` shows the repo uses one (S7). |
| `diataxis.md` | FAQ | The first sentence of an answer is the answer, never a count or a lead-in to a list. | Diátaxis treats an FAQ as reference and sets no form for an answer. | An answer opened with `The panel has three fields.` (S46). |
| `diataxis.md` | Explanation | When the request lists its facts, the page says only those. | Diátaxis lets an explanation range widely over context and connections. | A writer added a file path and a flag from the project's README to a page whose facts the request listed (S56). |
| `diataxis.md` | How-to guide | One line gives the starting point. | Diátaxis asks for no such line. | It replaces a prerequisites section, which Diátaxis keeps out of a how-to (S58). |

## Rules that belong to no method

`editing.md` holds the rules for changing or reviewing a document that already exists. No published method covers that, so these are the skill's own rules. They set no document's structure; they keep an edit from rebuilding a page to its template.

| What the skill says | Why it is kept |
|---|---|
| A review's fix says in a sentence what to change and holds no replacement text. | Asked to review a README, a writer wrote new README text as the fix (S18). |
| A correction from a source changes the contradicted fact and the tells; the title, headings and steps stay word for word. | Asked to correct a page, a writer renamed it to fit the how-to title rule (S32). |

## Source sections made optional

The source shows each of these as a standing part. The skill writes it only when the request gives its content, because an empty section gets filled with guesses.

| File | Template | Optional sections |
|---|---|---|
| `engineering.md` | RFC | Guide-level explanation, Reference-level explanation, Prior art, Future possibilities |
| `engineering.md` | Design doc | Cross-cutting concerns |
| `standards.md` | Postmortem | Trigger, Resolution, Detection, Lessons learned |
| `standards.md` | SOP | Summary of procedure, Definitions, Criteria and checklists, Quality control, References |

The SOP also keeps a header table in place of the title page that the EPA guidance describes.

## Source rules left out

- **PEP 8 on comments.** PEP 8 asks for comments in complete sentences with a capitalised first word, and sets the spacing of block and inline comments. The template carries one of its rules only: a comment that states the obvious is left out. The rest is layout, which the code's own formatter or convention decides.
- **Rust RFC header and GitHub's feature suggestions.** Both are in the first table, in the rows for the RFC and CONTRIBUTING.

## Sources not read in full

- **Minto Pyramid and SCQA.** Barbara Minto's book is not open to read, so `pyramid.md` cites the Wikipedia articles on her and on the MECE principle. SCQA is named there and described nowhere open.
- **BLUF and AIDA.** The army publication and E. K. Strong's 1925 book did not open, so both are cited through Wikipedia.
