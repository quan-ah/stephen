# Diátaxis: user guides and docs

Source: https://diataxis.fr. Documentation has four modes. Each page serves one mode. Most bad docs mix modes: a quick guide that turns into a feature tour, or a how-to with a "How it works" section.

| Mode | The reader wants | Page is | Title pattern |
|---|---|---|---|
| Tutorial | to learn, by doing | one guaranteed path to a first result | "Quick guide", "Get started with X" |
| How-to | to get a task done | numbered steps for one goal | "How to track a monthly budget" |
| Reference | to look up a fact | complete, dry, structured like the product | the thing: "Settings", "Error labels" |
| Explanation | to understand why | prose on context, reasons and trade-offs | "About X", "How X works" |

To place a section, ask (1) is it about doing or knowing? (2) is the reader learning or working? Doing + learning = tutorial, doing + working = how-to, knowing + working = reference, knowing + learning = explanation. A section that lands in another mode moves to that mode's page and leaves a link behind.

## Contents

- Quick guide
- How-to
- Reference
- API reference
- FAQ
- Explanation
- User guide
- Types that follow the how-to: runbook, upgrade guide, staff guide

## Quick guide = tutorial

```
# Quick guide
One sentence: what the reader will have made at the end.

1. <action>. <what they see: real output>
2. …  (3 to 6 steps, one path, no options, no "or")
N. <the first real result>

Next: [<how-to>](…) · [<reference>](…)
```

- Lives under the README's `## Usage` heading, as its first example, when the project has a README; links are relative to that file. Links only pages that exist.
- Warm: address the reader as "you".
- Uses the shortest path that works for everyone. Platform differences, install warnings and settings go to how-to pages.
- Shows output copied from the docs or the app, never invented. Where the output shows it, point out in a few words what to notice (`The unread count is on the last line`).
- When the source names the sign of a likely mistake at a step, flag it there in one line (`If the output does not show …, you have probably …`). This is not a second path.
- Teaches by doing only: at most one clause of "why" per step.
- Says nothing about what the app does out of sight, such as where it stores data or which file it creates, even when the source states it. Before you finish, delete any such sentence (`The first sync writes ~/.shelf/links.db.`).

## How-to

```
# How to <the goal>
One line: the starting point (what the reader already has).

1. <action>
   <the result, when they can see it>
2. …
If <condition>: <the one extra step>.

See also: [<reference page>](…)
```

- Keep each command whole, as the source gives it. Never split one command into a base command and an optional flag.
- One goal per page. Each variation the reader will meet gets one `If …:` line; a new goal gets its own page. A higher depth adds `If …:` lines, never sections.
- Links only a page the source names or the project has. No `See also` line otherwise.
- Assumes the reader can use the app. Never re-teaches syntax; links to the reference instead. A how-to has no table or list of options, flags, exit statuses or messages: a step shows the one command this goal needs, and the reference holds the rest.
- Has no "How it works", "Background" or "Tips" section. Those belong on explanation or reference pages. A step's result line shows only what the source says the reader sees. When you cut such a section, say in your reply which page it belongs on, and do not restate its content in a step.

## Reference

Tables or lists that mirror the product: one row per command, setting, field or error. Every item is covered and phrased the same way. Usage examples are fine; steps are not. Give a warning where the source gives one. For how to do a task or why a thing is so, link to the how-to or explanation page the project has.

## API reference

```
# <METHOD> <path>

<One line: what it returns.>

Auth: <the header>

| Parameter | Range or type | Default | Required |
|---|---|---|---|

Example response (<status>):
<the source's example, unchanged>

| Status | Meaning |
|---|---|
```

Every parameter row fills the Required column with yes or no. The status table has a row for every code, the success code included.

## FAQ = reference

```
# <Product> FAQ

## <A question in the reader's words?>
<The answer in the first sentence. Then the steps or the detail.>
```

One question per thing the source answers, and none whose answer the source lacks. The first sentence is the answer itself, never a count or a lead-in to a list (`There are three export formats.`). An answer that is a list names every item in that first sentence (`You can export as JSON, YAML or TOML.`); the detail of each item follows. So the question asks for what that first sentence gives: `Which export formats are supported?`, not `How do the export formats differ?`. An answer with steps names the whole path in its first sentence (`Open Settings, choose Backup and click Export.`), never the first step alone; the fields and the results follow.

## Explanation

Prose that answers "why": design reasons, trade-offs, the alternatives, history and how the parts relate. No steps. When the request lists its facts, they are the whole of what the page says: add no path, flag or example from another file in the project.

## User guide = a doc set

When the user asks for a user guide on one page, write it as a run of how-tos, then one reference part:

```
# <Product> user guide
<One line: what it is.>

## <A task, as a goal: Back up your links>
1. <action, with what its command or option does>:
   <the command>
   <only what the reader sees, when the source shows it>
If <condition>: <the option, explained here and nowhere else>.

## Reference
<The messages, then only what no task above explained.>
```

Each command and option is explained once, in one sentence of the first task that uses it. When the step says it (`To leave out archived links, add --active:`), no line after the command says it again (`--active leaves out archived links.`). A later task that needs the same option shows it in its command and says nothing more about it. Before you finish, search the guide for each command's and option's name, and delete from the reference part every one a task explained, even when the source has a full table of them. No closing summary.

Otherwise a user guide is several pages, not one long one. Use one file per page in `docs/`, plus a `docs/README.md` index grouped by mode:

```
## Get started
## How-to guides
## Reference
## Background
```

Use these four headings as written: tutorials go under Get started, and explanation pages under Background. The README is the landing page. It holds the quick guide (or links to it) and links into the index.

## Types that follow the how-to

A runbook, an upgrade guide and a staff guide are how-tos: the rules of "How-to" above hold for each, with one command or action per numbered step, in the source's order.

- **Runbook:** the title is `# Runbook: <the alert or symptom, word for word>`. A command the source ties to a condition is its own numbered step that starts with `If <condition>:`, never a bare step every reader runs; a fork gets a step for each side. It ends with `Fixed when: <the sign, with its time limit>.` and `If not fixed: <whom to call, with the number>.` Add no branch for a case the source does not cover.
- **Upgrade guide:** the title is `# How to upgrade <product> from <old> to <new>`. `Breaking change: <what now behaves differently, in full>.` comes before step 1, and step 1 is the backup. The last step is the command that confirms it, with its output. A `## Roll back` section follows, with its own numbered steps.
- **Staff guide:** its own template below, which stands in place of the how-to layout.

### Staff guide

For a colleague who needs to do a task (set up a signature, connect to the office printer) and is not technical. A procedure that named roles must follow every time, and that leaves records, is an SOP: see `methods/standards.md`.

```
# How to <the task>
One sentence: what this guide helps you do.

You need:
- <device, account, file>

## Step 1: <small goal>
1. <one action>.
   You will see: <the result on screen>.
2. …

## Check
<how to know it worked>

## Need help?
<who, and how to reach them>
```

When the source covers a path per device, these headings stand in place of every `## Step` heading (`###` inside a part), and each path starts from the beginning:

```
## On a computer
1. <open the app or address>.
2. <sign in, when the source asks for it>.
3. …

## On a phone
1. <open the app or address>.
2. <sign in, when the source asks for it>.
3. …
```

- Address the reader as "you". Keep the tone warm and patient; never tell the reader something is easy.
- Give one action per numbered step: one click, tap or entry. Opening the browser at an address counts as one. "Click **Continue**, then type your username and code" is three steps, and "Click **Label** and type a tag" is two. Opening the address is one step and signing in is the next. When the source does not describe the sign-in screen, signing in with one set of credentials is one step. Add "You will see:" after any step that changes the screen.
- Write UI labels exactly as the screen shows them, in bold. When the UI is in a different language from the guide, give the label as shown, with its translation in brackets.
- Replace every technical word with a plain one. A word the screen shows stays as the screen shows it. A how-to does not stop to explain.
- When the source has screenshots, put each one at its step: `![<what it shows>](img/<file>)`. Keep every path the source covers. Each path lists its own actions in full, opening and signing in included, one per numbered step; it never points back to another path ("as in the computer steps"). When the source does not describe a path's screens, never write a catch-all step (`Complete the request form`): write the steps the source gives, then one line, `_[the remaining steps on a tablet]_`.
- A guide that covers several tasks gets one `## Part` per task, with that part's steps and its check as `###` headings. Each part fills the whole template (You need, Step, Check); only the Need help section is shared. A second task the source covers, such as archiving, is a part, not a step. Each Check follows its own task's steps.
- A warning goes in the step it applies to. The template has no "Note" or "Remember" boxes.

