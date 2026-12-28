# Stephen

Rules for changing the `writing` skill. They hold for every edit to `skills/writing/` and `tests/`.

## Publish only what passes

- A document type is published when its scenario is approved, as "Test before you approve" defines. Published means it is named in the skill's description, the type table in `SKILL.md`, a method file and `docs/document-types.md`.
- When a type fails, fix its rule and run it again. When it still fails after a second fix, remove the type from all four places and move its scenario to `tests/failed-cases.md`. The generic template then covers it.
- `tests/scenarios.md` and `docs/document-types.md` list no scenario or type the skill fails.

## Use published methods only

- The method comes first. Add a type by naming the published method it fits. Write no type that fits none, and stretch no method to cover it.
- Every method file names its method and source at the top, and a single-type standard is named in its template's heading. The "Sources" table in `docs/document-types.md` gives each method's source: the author's page, book or standard.
- A source must be open to read: none behind a paywall. Cite a source whose page no longer opens by name with its Wikipedia article. Use no weak source, such as a vendor's template page.
- Never write a method of your own, and never rename or blend published ones. A type with no published method gets no template: it uses the generic template or is removed.
- A template says what its source says. Where a test scenario needs a rule the source lacks, or the source asks for a part the request cannot fill, record the difference in `docs/deviations.md` in the same change: what the skill says, what the source says, and the scenario that needs it. Remove a difference that is not on that page.
- One method lives in one place. A second type that follows the same method links to that section and adds only its own differences.

## Test before you approve

- Test one section at a time: one method file, or one part of `SKILL.md`. Run only that section's scenarios, and start the next section when this one is approved. Never run all scenarios in one go.
- Sonnet is the standard. Run each scenario three times on Sonnet. A scenario is approved when all three attempts pass.
- Run each scenario once on Haiku, for information. A failure there is logged. It neither blocks approval nor removes the type.
- Opus judges and does not write test outputs: it costs more, and Sonnet is the standard.
- An edit inside one type's part of a method file withdraws the approval of the scenarios that use that part, until they are run again. Any other edit to a section withdraws the whole section's approval. The other scenarios keep a pass only when all three Sonnet attempts passed and the audit agreed, and the log names the commit for each.
- A release may ship on a spot check when `tests/results.md` and `README.md` say so; the edited sections stay unapproved until their full run.
- Run the without-skill baseline again only for a scenario whose prompt or rubric changed. A removed scenario is taken out of the results.
- Follow the rounds in `tests/plan.md`. Record a result only after its run finishes, with the commit it ran on.
- Log every round as a row in `tests/log.md`. Keep the outputs and verdicts in `tests/runs/<commit>/`, which is not committed, until `tests/examples.md` has been updated from them.

Keep the writer, the judge and the record apart, so no result rests on a model's word:

- **Writer.** A fresh subagent per attempt. It reads the prompt from a file, never sees the rubric or another attempt, and saves its output to `<run-dir>/S<n>-<model>-<attempt>.md`.
- **Judge.** Another fresh subagent, on Opus. It gets the output file, the rubric and the fixture files, and nothing the writer said. For each rubric line it answers pass or fail and quotes the output line that decides it.
- **Check the judge.** Search the output file for each quote. A verdict whose quote is not in the file word for word is void: judge that line again.
- **Lint.** Run `python3 skills/writing/lint.py` on each output file yourself. Never take a subagent's report of the lint.
- **Record.** Copy results from the output files and the verdicts. Never write a result from memory, from a subagent's summary or before the subagent returns.

## Follow Wikipedia's signs of AI writing

- The prose rules in `SKILL.md` and `lint.py` follow [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Read the page before you change either file, and add every sign it lists that fits a document this skill writes.
- A phrase a script can match goes in `lint.py` with a line in its self-check. A sign that needs judgement goes in `SKILL.md`.
- Run `python3 skills/writing/lint.py --self-check` and lint the repo's own `.md` files after each change to the lint.

## Depend on no other skill

- No file in `skills/writing/` names another plugin's skill or follows another plugin's schema. The skill works the same with nothing else installed.
- When another skill sets a document's structure, this one keeps that structure and checks the prose. The README's "Works with" section is the only place that names other plugins.

## Keep the ZIP current

- `dist/stephen.zip` is the plugin as Claude on the web takes it through "Upload plugin", and the README links to it. Run `python3 package.py` after every change to `skills/writing/` or `.claude-plugin/plugin.json` and commit the ZIP with the change.
- Raise `version` in `.claude-plugin/plugin.json` with every change to `skills/writing/` that is pushed. An installed plugin stays on its version until the number changes.
