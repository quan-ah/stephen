# How to run the full test

You have a clean working tree at the commit to test, and the section order in [scenarios.md](scenarios.md).

1. Run `python3 skills/writing/lint.py --self-check` and `git status --short`.
   The first prints `self-check ok` and the second prints nothing.
2. Note the commit with `git rev-parse --short HEAD`. Every file and log row of this run carries it.
3. Tell each writer to treat `~/.claude/stephen.local.md` as absent, so its rules do not decide the output, and leave the file in place. Record its checksum, and check after the run that it is unchanged.
4. Take the first section in the order that `tests/log.md` does not show as approved at this commit.
5. Round 1, smoke: write each of the section's scenarios once on Sonnet. Each writer is a fresh subagent. It reads the prompt from a file and follows `skills/writing/SKILL.md` from this repo. It saves its output to `tests/runs/<commit>/S<n>-sonnet-1.md`, and what it would say to the user to `S<n>-sonnet-1.reply.md`.
6. Judge each output with a fresh Opus subagent. Give it the rubric, the fixture files and a copy of the output under a random name, so it cannot tell which model wrote it. It answers pass or fail for each rubric line and quotes the line that decides it. Save the verdict beside the output as `S<n>-sonnet-1.verdict.md`.
7. Run `python3 tests/check.py <commit> <map> <results>`. It searches each output for the quotes in its verdict, runs `python3 skills/writing/lint.py` on it and saves the verdict file.
   A quote that is not in the file word for word voids that verdict line; judge the line again.
8. Add one row to `tests/log.md` for the round.
9. Round 2, depth: write attempts 2 and 3 on Sonnet, then repeat steps 6 to 8.
10. Round 3, other models: write each scenario once on Haiku, then repeat steps 6 to 8. Opus does not write: the skill is made for Sonnet, Haiku and cheaper models. These rows are for information: a failure is logged and does not block approval.
11. Audit: a second fresh Opus subagent, which has not seen the first verdict, judges every failed output and a random 15% of the passed ones. Log the audit as its own row.
12. Mark the section approved in `tests/log.md` when all three Sonnet attempts of every scenario passed and the audit agrees. Then go back to step 4.
13. After the last section, run S23: each of its prompts once on each model through the headless CLI, with the plugin installed at the tested commit.
14. Write one output with no writing skill, on each model, for each scenario whose prompt or rubric changed since its baseline. The baseline covers S1, S4, S5, S6, S7, S8, S14, S19, S24, S27, S32, S39, S41, S45, S47, S48, S57, S78, S94 and S97. Write it with a headless `claude -p` session in a scratch git project outside this repo, with the Skill tool turned off and `tests/fixtures` copied in. Save each as `S<n>-<model>-without.md`, judge it as in steps 6 and 7, and log it.
15. Write the totals from `tests/log.md` into [results.md](results.md).
16. Replace the pairs in [examples.md](examples.md) from `tests/runs/<commit>/`, then delete the folder.

Run the writers, judges and auditors from a workflow script, so each step runs as written and none depends on what the session remembers. Run the lint and the quote search as commands, and copy every log row from the files.

[harness/](harness/) holds the scripts for one section. Set `STEPHEN_WORK` to a folder outside the repo: the judge briefs and maps hold the rubrics, so no writer may reach them.

1. Run `STEPHEN_WORK=<folder> python3 tests/harness/section.py <commit> <section number> S1,S2,…`.
   It writes the prompts and judge briefs, and prints the workflow's args.
2. Run the workflow `tests/harness/section.js` with those args. It stops after round 1 when a Sonnet output fails.
3. Run `STEPHEN_WORK=<folder> python3 tests/harness/finish.py <section number> <commit>`.
   It runs `check.py` on each round and on the audit, and prints the passes and failures.
4. Add each round's row with `STEPHEN_WORK=<folder> python3 tests/harness/row.py <section> <round> <model> <passed> <failed> <approved> <tokens>`.

If a Sonnet output fails: read the output and the verdict, and decide whether the skill slipped, the rubric is stricter than the skill, or the judge is wrong. Fix the rule or the rubric, commit, and start the section again from step 1.

If the judge and the auditor disagree: a third fresh Opus subagent judges the output, and the majority decides.

If a type still fails on Sonnet after two fixes: remove it from the description, the type table, its method file and `docs/document-types.md`, and move its scenario to [failed-cases.md](failed-cases.md).

If a section is edited after its approval: its approval is withdrawn; run the section again.

If a scenario is removed: take it out of [scenarios.md](scenarios.md) and out of the results. The without-skill baseline is not run again for it.

See also: [CLAUDE.md](../CLAUDE.md)
