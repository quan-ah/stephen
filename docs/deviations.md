# Where the skill departs from its sources

<sub>Checked on 30 Nov 2026, against the skill as this commit holds it.</sub>

Each template in `skills/writing/methods/` follows a published source, listed in [document types](document-types.md). This page lists every place a template says more than its source, or less, and why. The skill keeps a departure only when a test scenario needs it, or when the output is plain text and the source assumes something else.

## Rules the source does not state

| File | Template | What the skill says | What the source says | Why it is kept |
|---|---|---|---|---|
| `diataxis.md` | How-to | A command stays whole, as the request or its files give it. | Diátaxis does not speak of commands. | S58's rubric wants the commands to be the fixture's own. |
| `diataxis.md` | How-to | One line gives the starting point. | Diátaxis asks for no such line. | It replaces a prerequisites section, which Diátaxis keeps out of a how-to (S58). |
| `diataxis.md` | FAQ | The first sentence of an answer is the answer, never a count or a lead-in to a list. An answer that is a list names its items there, and its question asks for that list. | Diátaxis treats an FAQ as reference and sets no form for an answer. | An answer opened with `The panel has three fields.`, and a later one named one field of three (S46). |
| `diataxis.md` | Explanation | When the request lists its facts, the page says only those. | Diátaxis lets an explanation range widely over context and connections. | A writer added a file path and a flag from the project's README to a page whose facts the request listed (S56). |
| `bluf.md` | Email, letter | A date is written so it cannot be misread (`13 Nov 2026`), and an amount carries its currency. | AR 25-50 sets its own military date form and says nothing of currency. | A reader in another country reads `11/13` two ways. S4 is the email that carries a date and an amount. |
| `pyramid.md` | Proposal, business case | An option gets a drawback or benefit only when the request or its files state it. | Minto asks for each point to rest on its evidence and does not speak of options. | A proposal said hiring `leaves us without a forklift of our own when the hire ends`, which the request does not give (S37). |
| `pyramid.md` | Memo, proposal, PRD | Situation and complication lead into the answer; no question is printed after the recommendation. | Minto's SCQA names situation, complication, question and answer. | Printing a question right after stating the answer reads as rhetorical filler (S11, S37). |
| `pyramid.md` | White paper, audit report | Neither has a situation and complication paragraph. The answer comes first and the points follow. | Minto's order is the answer, then the situation, the complication and the question, then the points. | The reader asked for the paper or the audit and knows the context. S89 and S6 test the two layouts as they stand. |
| `news.md`, `SKILL.md` | All types | No question to the reader and no closing line. | The inverted pyramid allows a hook before the news and a kicker after it. | `SKILL.md` counts an engagement question and a moral closer as AI tells (S43). The news still comes first. |
| `news.md` | All types | A date stays with the fact the source gives it for. | The inverted pyramid orders the facts and says nothing of dates. | A press release gave a delivery service the warehouse's opening date as its start (S44). |
| `aida.md` | All AIDA copy | Each fact appears once. A social post leaves out an interest or desire step that could only repeat an earlier step, line 1 included, with no marker; other AIDA types mark an empty step `_[…]_`. | AIDA has four steps: attention, interest, desire, action. It does not say what to do when the facts run out. | A post from one fact gave it twice, first in interest and desire, later in line 1 and interest (S97). Leaving the step out avoids both repetition and a bare marker in a short post. |
| `aida.md` | Product description | The description gives how to buy only when the request says how. | The action step asks the reader to act. | A writer invented `Buy it in our online shop` (S75). The action step can now be a price and a warranty alone. |
| `aida.md` | Product description | The main benefit in the first line keeps the source's words, with its figure or limit. | AIDA asks the first step to win attention and does not limit the claim. | A writer turned `cold for 24 hours and hot for 12` into a promise with no time limit (S75). |
| `engineering.md` | Design doc | A date or status goes under the title, and an open question goes in the design part it concerns. | The form is free beyond the named sections. | A fact from the request needs a place, or it is dropped or gets a heading of its own (S24). The title line `# <System>: <change>, design` is also the skill's own. |
| `engineering.md` | RFC | A comment deadline goes in the Summary. The template leaves out the four header lines. | The Rust template has a feature name, start date, RFC PR and issue, and no deadline. | The header lines belong to Rust's own process, so a title line `# RFC: <the proposal>` stands in for them. A deadline is common in a request and needs a place (S65). |
| `engineering.md` | RFC | The template leaves out any section the request gives nothing for. | The Rust template has all nine headings. | The request gives nothing for some sections, and the skill invents no content. S65 fails a Prior art or Future possibilities section the prompt gives nothing for. |
| `engineering.md` | User story | Acceptance criteria are numbered, one Given-When-Then sentence each. | Dan North writes a titled scenario with Given, When and Then on separate lines. | One line per criterion keeps one behaviour per criterion (S35). The order given, when, then is kept. |
| `engineering.md` | Test cases | A title, and a Scope line and an Environments line when the request gives them. | Dan North's article has scenarios only. | A request for a test plan gives its scope and environments, and they need a place (S66). |
| `engineering.md` | Comments | A comment says why, or what the code cannot show. | PEP 8 says a comment that states the obvious is a distraction. | The positive form of the same rule (S36). |
| `engineering.md` | Code review comment | A comment says what is done well only when the request says it. | Google's guide encourages telling the author what they did well. | A writer with no such fact invents praise (S69). |
| `engineering.md` | Code review comment | Every comment gives the why. A change that must be made carries no label. | Google's guide says the why is helpful and not always needed, and suggests labels for severity. | A comment with no reason reads as an order (S69). |
| `engineering.md` | Changelog, release notes | One line per change. A Fixed line states the new behaviour. Release notes are one version's entry. | Keep a Changelog sets the headings, the order and the date format. | A change written as the bug it fixed tells the user nothing new (S15, S25). |
| `engineering.md` | Changelog | The changelog leaves out a change the user cannot notice, such as a refactor. | Keep a Changelog asks for "notable changes" and does not say which those are. | S15's request lists a refactor, and its rubric wants it left out or not described as internals. |
| `engineering.md` | Commit message | No type prefix on the subject. Body lines are broken at about 65 characters. | Chris Beams gives seven rules: none is about prefixes, and the body wraps at 72. | A prefix such as `feat:` belongs to another convention. The rule gives way when `git log` shows the repo uses one (S7). Breaking at 65 keeps every line under the source's 72. |
| `engineering.md` | PR description | An optional line on how the change was tested, with the commands and their result. Plain paragraphs, with no heading. | Google's guide asks for what changed and why, and its examples are plain paragraphs. | A request often says how the change was tested, and that fact needs a place (S16). The line appears only then. |
| `engineering.md` | PR description | A repo's own pull request template is filled in instead, and the first line is the title. | Google's guide describes a change description and no template file. | A repo's own convention comes first, as for a commit message. No scenario tests it yet. |
| `project-files.md` | README | What goes in each section: a one-sentence description, installation steps that fit the reader (deploy from the source code, or download), a configuration table under Installation, operations commands under Usage, and the badge rules. No other `##` heading is allowed. | Make a README names the sections as suggestions, and suggests Shields for badges. | The section names alone do not say where a project's variables and commands go, and one attempt added a `## Tests` heading (S27). |
| `project-files.md` | README | `cp <file> <file>` is allowed when the source file is in the repo, and `git clone` uses the git remote URL only when the README is at that repo's root; otherwise a clone marker is used. | Make a README shows a generic install example and sets no rule on `cp` or `git clone`. | Stops a README from inventing a clone URL for a subfolder or a repo with no remote (S27). |
| `project-files.md` | README | The first Usage example follows the Diátaxis tutorial rules. | Make a README asks for examples and says no more. | It keeps the example one a new reader can run. Two methods meet in one section here. |
| `project-files.md` | README, CLAUDE.md, AGENTS.md | A check runs only a test or a command that reads: never one that deploys, installs or deletes. | Neither Make a README nor Anthropic's guide says which commands to run. | The rule to check a command would otherwise reach a deploy or a backup command. No scenario tests it yet. |
| `project-files.md` | CLAUDE.md, AGENTS.md | A new file takes every command, path and rule from the repo's files and the request. | Anthropic's guide lists what the file holds and does not say where each item comes from. | The cleanup rule on adding nothing would otherwise forbid writing a new file. No scenario tests it yet. |
| `project-files.md` | CLAUDE.md, AGENTS.md | Every path, command, symbol and env var is checked with `ls` or `grep`, and the test command is run: one that errors or runs no tests has failed. | Anthropic's guide says to review the file and remove outdated instructions, and names "references to files or commands that don't exist" as a problem. It does not say to run a command. | A cleanup kept `python3 -m unittest`, which exists and runs no tests in the fixture (S26). |
| `project-files.md` | CLAUDE.md, AGENTS.md | A cleanup adds nothing the file did not say; a new rule is suggested in the reply. | Anthropic's guide says to add a rule when a mistake repeats, and agents.md calls the file living documentation. | The rule covers a cleanup, where the writer has no such history to go on (S26). |
| `standards.md` | SOP | A step that is a requirement says "must". A step names a role, not a person. Records say how long they are kept. | EPA asks for clear wording, names "individuals or positions" and asks for "record storage information". | "Should" leaves a reader unsure whether a step is required (S17). |
| `standards.md` | Postmortem | A summary of three sentences at most, with the duration and impact figures. A title with the date. Action items as a list with owner and date. A person is named only as an action owner. | The SRE example has a one-sentence summary, header lines for date, authors and status, an action table with no dates, and names in its timeline. | The summary must stand alone, and plain text carries a list better than a table (S34). Naming no one elsewhere keeps the document blameless, which is the source's own principle. |
| `standards.md` | Bug report | One command or action per step. The title names the command or screen. Expected comes before Actual. | Mozilla asks for precise steps and a short summary, and shows both orders of Expected and Actual. | A step with two actions cannot be told apart when one fails (S33). |
| `standards.md` | Slides | One `Evidence:` line names a visual and says what it shows. | Assertion-evidence puts the visual itself on the slide. | The skill writes text, so it describes the visual for whoever builds the slide. |
| `standards.md` | Slides | Slide 1's title carries the recommendation and the ask. A secondary detail goes on a `Notes:` line. | Assertion-evidence asks for a sentence headline on every slide and puts secondary details in the notes pages. | A deck to management has an ask, and it needs one place (S47). The `Notes:` line is the notes page in plain text. |
| `standards.md` | Slides | Figures stay as the source gives them; derived figures worked out from two others are left out. | Assertion-evidence does not forbid arithmetic on source figures. | S47's rubric wants each figure on a slide to come from the prompt. |
| `standards.md` | Feedback | An optional `Next:` line, only when the request gives a step or a wish. | SBI ends at impact, or at a question about intent. | Feedback requests often carry a next step, and it needs one place to go (S48). |
| `standards.md` | Feedback | A negative point is not softened or placed between two compliments. | The source does not mention it. | Softening hides the impact, which SBI exists to state (S48). |
| `standards.md` | Handover note | Each SBAR part holds work items: what is handed over, what is done, what is left and blocked, what to do first. | SBAR was written for clinical handover: the patient's status, history, the assessment and what is required. | The four parts and their order are kept; only their content is a project's (S41). |
| `standards.md` | UI microcopy | A button label is a verb. An error has no `Oops`. Each text is one short line. | Apple says a verb is "almost always" best and that such interjections are "typically unnecessary". | The firmer rule is easier to hold and stays inside the source's (S59). |

## Layouts the skill adds to a general method

Diátaxis, BLUF, the Minto Pyramid, the inverted pyramid and AIDA each give a principle and an order. None gives a layout for every type of document. The layout of each type below is the skill's own: it keeps the method's order, and the scenario named tests it. No source states the word limits.

| File | Type | What the skill adds | Scenario |
|---|---|---|---|
| `diataxis.md` | Quick guide | 3 to 6 steps on one path, and a `Next:` line | S1 |
| `diataxis.md` | How-to | The `How to …` title, `If …:` lines and a `See also` line | S2, S58 |
| `diataxis.md` | API reference | The title, the `Auth:` line, and the parameter and status tables | S67 |
| `diataxis.md` | FAQ | It is placed under reference, with one question per heading | S46 |
| `diataxis.md` | User guide | A run of how-tos with one reference part, or a `docs/` index with four headings | S93, S57 |
| `diataxis.md` | Staff guide | It is placed under how-to, with You need, Step (or a heading per device such as On a computer and On a phone for alternative paths), Check and Need help, and one action per step | S3 |
| `diataxis.md` | Runbook | It is placed under how-to, with the alert as title, `Fixed when` and `If not fixed` | S64 |
| `diataxis.md` | Upgrade guide | It is placed under how-to, with the breaking change first and a Roll back section | S68 |
| `bluf.md` | Email | The subject pattern, two opening lines, a list of supporting facts and an optional attachments line | S4 |
| `bluf.md` | Executive summary | Under 200 words | S38 |
| `bluf.md` | Staff announcement | The `What to do:` list and the `Questions:` line | S39 |
| `bluf.md` | Status report | The Done, Next and Blocked line, and a colour marked `(proposed)` | S12 |
| `bluf.md` | Chat message | 60 words or fewer, with no greeting or sign-off | S86 |
| `bluf.md` | Status page notice | 70 words or fewer, with a `Next update:` line | S87 |
| `bluf.md` | Complaint letter, meeting invitation | What lines 1 and 2 hold | S81, S72 |
| `bluf.md` | Customer-support reply | Numbered steps under `To fix it:`, and one sentence of apology at most | S40 |
| `bluf.md` | Meeting notes | Decisions, Actions and optional Open questions | S13, S94 |
| `pyramid.md` | Memo | No title and no closing section | S11 |
| `pyramid.md` | Proposal, business case | A title and an options table | S37 |
| `pyramid.md` | White paper | One heading per point, written as a sentence | S89 |
| `pyramid.md` | Audit report | Severity headings, `file:line`, one fix per finding and Verified clean | S6 |
| `pyramid.md` | Project brief | The six labelled lines | S73 |
| `pyramid.md` | PRD | Requirements, Success measure, and optional Out of scope and Open questions | S85 |
| `news.md` | Blog post | The action is in paragraph 1 | S43 |
| `news.md` | Press release | Who, what, when and where in paragraph 1, and the press contact last | S44 |
| `news.md` | Newsletter | A subject line, and each item in the same shape | S45 |
| `news.md` | Case study | The result in the title and paragraph 1, then the problem, the action and the quote | S77 |
| `aida.md` | Section of a page | Capability bullets and a proof line | S5 |
| `aida.md` | Landing page | One section per capability, and one call to action at the end | S78 |
| `aida.md` | Social post | Short paragraphs with no headings, and hashtags only on request | S8 |
| `aida.md` | Product description | A specification list, limits and care, and the price in the action step | S75 |

## Rules that belong to no method

`editing.md` holds the rules for changing or reviewing a document that already exists. No published method covers that, so these are the skill's own rules. They set no document's structure; they keep an edit from rebuilding a page to its template.

| What the skill says | Why it is kept |
|---|---|
| A review runs the lint on the document and checks it against the prose rules in `SKILL.md`; each hit is a mismatch on the list. | An independent critique found that a review never ran the lint the skill's description promises. S18 tests the review. |
| A review's fix says in a sentence what to change and holds no replacement text. | Asked to review a README, a writer wrote new README text as the fix (S18). |
| A correction from a source (when the user asks for the fix) changes the contradicted fact and the tells; the title, headings and steps stay word for word. | Asked to correct a page, a writer renamed it to fit the how-to title rule (S32). |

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
- **Intent, the fourth part of SBII.** The Center for Creative Leadership adds a question about the person's intent, to ask in conversation. The template writes it only when the request asks for one.
- **Army memorandum layout.** AR 25-50 also puts references in the first paragraph and holds a memorandum to one page. These are rules for an army memorandum; the skill keeps the regulation's principle, the main point first, and its rules on voice, sentence length and subject length.
- **Apple on layout.** Apple also says to show an error close to the problem and to give an empty state a button or link. The skill writes the text only.
- **Bugzilla's own fields.** Mozilla requires a Component and asks for a Build ID. Both belong to Bugzilla.
- **Rust RFC header.** It is in the first table, in the rows for the RFC.

## Sources not read in full

- **Minto Pyramid and SCQA.** Barbara Minto's book is not open to read, so `pyramid.md` cites the Wikipedia articles on her and on the MECE principle. Her own site names the situation, complication and question framework, and the MECE article names SCQA; neither says where the block goes, so the template puts it after the answer.
- **BLUF and AIDA.** The army's own page for AR 25-50 no longer opens, and an archived copy does. E. K. Strong's 1925 book is on the Internet Archive as scanned text, which was searched and not read end to end. Both are also cited through Wikipedia.
