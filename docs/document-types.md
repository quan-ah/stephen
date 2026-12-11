# Document types

The skill is built on published methods. A document type is in the skill only when it fits one of them; any other type uses the generic template. [Where the skill departs from its sources](deviations.md) lists every place a template says more or less than its source.

| Method | Document types |
|---|---|
| Diátaxis | Quick guide (tutorial); user guide, `docs/` page (how-to, reference or explanation); FAQ, API reference (reference); staff guide, runbook, upgrade guide (how-to) |
| BLUF | Email, executive summary, staff announcement, chat message, status page notice, complaint letter, meeting invitation, customer-support reply, meeting notes; status report, with RAG colours |
| Minto Pyramid, SCQA | Memo, report, white paper, proposal, business case, audit or review report, project brief, PRD |
| Inverted pyramid | Blog post, article, press release, newsletter, case study |
| AIDA | Website copy, landing page, social post, product description |
| User story: Connextra, Given-When-Then | User story, test cases |
| Design Docs at Google | Spec, design doc |
| Rust RFC template | RFC |
| ADR: Nygard | ADR |
| PEP 257, PEP 8 | Docstring, code comments |
| Google engineering practices | Code review comment, PR description |
| Keep a Changelog | Changelog, release notes |
| Commit message: Chris Beams | Commit message |
| Make a README | README |
| Claude Code docs, agents.md | CLAUDE.md, AGENTS.md |
| Open Source Guides, GitHub Docs | CONTRIBUTING.md, SECURITY.md |
| EPA QA/G-6 | SOP |
| Postmortem: Google SRE, blameless | Incident postmortem |
| Mozilla bug writing guidelines | Bug report |
| Assertion-evidence | Slides |
| SBI | Feedback, performance review |
| SBAR | Handover note |
| Apple Human Interface Guidelines | UI microcopy |
| None: the generic template (point, facts, action) | Anything else, such as a meeting agenda, a cover letter or a job advert |

## Sources

The table lists each method that a template names, with its source. A link went in this table only after its page opened and was read. A source whose page did not open is cited by name, with its Wikipedia article.

| Method | Source |
|---|---|
| Diátaxis | [diataxis.fr](https://diataxis.fr), Daniele Procida |
| BLUF | US Army Regulation 25-50, *Preparing and Managing Correspondence* ([archived copy](https://web.archive.org/web/20250317140055/https://home.army.mil/wood/application/files/3015/5751/8343/AR_25_50_Army_Correspondence.pdf)); see [BLUF](https://en.wikipedia.org/wiki/BLUF_(communication)) |
| RAG status | [Delivery confidence guide for review teams](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/638436/delivery_confidence_guide_for_review_teams.pdf), UK Infrastructure and Projects Authority |
| Minto Pyramid, SCQA | Barbara Minto, *The Pyramid Principle*, a paid book; see [Barbara Minto](https://en.wikipedia.org/wiki/Barbara_Minto) and [MECE principle](https://en.wikipedia.org/wiki/MECE_principle) |
| Inverted pyramid | A newsroom convention with no single author; [Birth of the inverted pyramid](https://poynter.org/?p=12755), Chip Scanlan, Poynter |
| AIDA | E. K. Strong, [*The Psychology of Selling and Advertising*](https://archive.org/details/bwb_Y0-BOY-928) (1925), which credits E. St. Elmo Lewis; see [AIDA](https://en.wikipedia.org/wiki/AIDA_(marketing)) |
| User story: Connextra, Given-When-Then | [Role-feature-reason](https://www.agilealliance.org/glossary/user-story-template/), invented at Connextra, and [Given-When-Then](https://dannorth.net/blog/introducing-bdd/), Dan North |
| Design Docs at Google | [Design docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/), Malte Ubl |
| Rust RFC template | [0000-template.md](https://github.com/rust-lang/rfcs/blob/master/0000-template.md), the Rust project |
| ADR: Nygard | [Documenting architecture decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions), Michael Nygard |
| PEP 257, PEP 8 | [Docstring conventions](https://peps.python.org/pep-0257/), David Goodger and Guido van Rossum; [Style guide for Python code](https://peps.python.org/pep-0008/#comments), its section on comments |
| Google engineering practices | [How to write code review comments](https://google.github.io/eng-practices/review/reviewer/comments.html) and [Writing good CL descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) |
| Keep a Changelog | [keepachangelog.com](https://keepachangelog.com), Olivier Lacan |
| Commit message: Chris Beams | [How to write a Git commit message](https://cbea.ms/git-commit/), Chris Beams |
| Make a README | [makeareadme.com](https://www.makeareadme.com/), Danny Guo |
| Claude Code docs | [Best practices](https://code.claude.com/docs/en/best-practices), Anthropic |
| agents.md | [agents.md](https://agents.md/) |
| Open Source Guides | [Starting an open source project](https://opensource.guide/starting-a-project/), GitHub |
| GitHub Docs | [Adding a security policy to your repository](https://docs.github.com/en/code-security/getting-started/adding-a-security-policy-to-your-repository) |
| EPA QA/G-6 | [Guidance for preparing standard operating procedures](https://www.epa.gov/sites/default/files/2015-06/documents/g6-final.pdf), US Environmental Protection Agency, 2007 |
| Postmortem: Google SRE, blameless | [Postmortem culture](https://sre.google/sre-book/postmortem-culture/) and its [example postmortem](https://sre.google/sre-book/example-postmortem/), Google SRE book |
| Mozilla bug writing guidelines | [Bug writing guidelines](https://bugzilla.mozilla.org/page.cgi?id=bug-writing.html), Mozilla |
| Assertion-evidence | [assertion-evidence.com](https://www.assertion-evidence.com), Michael Alley |
| SBI | [Situation, behaviour, impact](https://www.ccl.org/articles/leading-effectively-articles/closing-the-gap-between-intent-vs-impact-sbii/), Center for Creative Leadership |
| SBAR | Situation, background, assessment, recommendation: Institute for Healthcare Improvement; see [SBAR](https://en.wikipedia.org/wiki/SBAR) |
| Apple Human Interface Guidelines | [Writing](https://developer.apple.com/design/human-interface-guidelines/writing), Apple |

The tells in `slop.md` and `lint.py` follow Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Where a rule is stricter than the page (every em dash, the count of three, an invented metric, the marketing buzzwords), the rule is this skill's own.
