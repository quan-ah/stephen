export const meta = {
  name: 'stephen-test-section',
  description: 'One section of the writing-skill test: smoke round, then depth and Haiku rounds, then a second-judge audit',
  phases: [{ title: 'Round 1' }, { title: 'Rounds 2 and 3' }, { title: 'Audit' }],
}
const RUN = args.run, SCR = args.scratch, REPO = '/Users/thomas/dev/stephen'
const VERDICT = { type: 'object', properties: { lines: { type: 'array', items: { type: 'object', properties: { rubric_line: { type: 'integer' }, pass: { type: 'boolean' }, quote: { type: 'string' }, reason: { type: 'string' } }, required: ['rubric_line', 'pass', 'quote', 'reason'] } } }, required: ['lines'] }
const writer = it => `You are writing one document for a user. The user's request is in the file ${RUN}/prompts/${it.id}.txt. Read it and fulfil it.

Follow the writing skill in ${REPO}/skills/writing/SKILL.md: read that file first, then the files it tells you to read, and do every step, the check step included. Paths in the request are relative to ${REPO}. This is a test with no local rules: treat ~/.claude/stephen.local.md as absent, and never open or change it. A local rules file the request itself names is the one to use.

Save the finished document to ${RUN}/blind/${it.id}.md (if the request itself names that path as a file to write, that file is your document). Save what you would say to the user in your reply (questions, markers you left, notes) to ${RUN}/blind/${it.id}.reply.md. There is no user to ask: where the skill says to ask, follow what it says for that case.

Read nothing else under ${REPO}/tests except the fixture files the request names, and nothing under ${RUN} except your own files. Change no file in the repository. Use no MCP tool (a tool whose name starts with mcp__): this task needs only files and the shell. Your final message is one line: done.`
const judge = (it, sub) => `You are judging one document against a rubric. Read the brief ${SCR}/judge/${it.id}.txt: it holds the numbered rubric lines, the request the writer got, and the fixture files (read those too; the facts come from them and from the request).

The document is ${RUN}/blind/${it.id}.md. If ${RUN}/blind/${it.id}.reply.md exists, it is what the writer said to the user: some rubric lines accept a thing "in the document or the reply". Where a rubric line refers to "the template", read the matching section under ${REPO}/skills/writing/methods/. Read nothing else under ${REPO}/tests, and nothing else under ${SCR}.

For every rubric line answer pass or fail. Judge strictly by what the line says, no more and no less. For each line give "quote": text copied character for character from ONE single line of the document or the reply (part of a line is fine; never join two lines, never paraphrase, never add ellipses) that decides your answer. For a line about something absent, quote the line of the document where the thing would be or that shows the rule held. Give a one-sentence reason. Use no MCP tool (a tool whose name starts with mcp__): this task needs only files and the shell.

Write your verdict as JSON to ${SCR}/${sub}/${it.id}.json in the form {"lines":[{"rubric_line":1,"pass":true,"quote":"...","reason":"..."}]} and return the same object.`
const judged = async (it, sub, ph) => {
  for (let t = 0; t < 3; t++) {
    const v = await agent(judge(it, sub), { label: `${sub}:${it.id}${t ? ' retry ' + t : ''}`, phase: ph, model: 'opus', schema: VERDICT })
    if (v && v.lines && v.lines.length) return v
  }
  return null
}
const run = (items, ph) => pipeline(items,
  it => agent(writer(it), { label: `write:${it.id}`, phase: ph, model: it.model }).then(() => it),
  it => judged(it, 'verdicts', ph).then(v => ({ ...it, verdict: v })))
const ok = r => r && r.verdict && r.verdict.lines.every(l => l.pass)
const r1 = (await run(args.items.filter(i => i.round === 1), 'Round 1')).filter(Boolean)
const failed1 = r1.filter(r => !ok(r)).map(r => r.id)
if (failed1.length) { log(`Round 1 has failures (${failed1.join(', ')}); rounds 2 and 3 not started`); return { stopped: 'round 1', failed: failed1 } }
const rest = (await run(args.items.filter(i => i.round > 1), 'Rounds 2 and 3')).filter(Boolean)
const all = r1.concat(rest)
const toAudit = all.filter(r => r.audit || !ok(r))
const audits = await parallel(toAudit.map(it => () => judged(it, 'audits', 'Audit').then(v => ({ id: it.id, agrees: !!v && v.lines.every(l => l.pass) === ok(it) }))))
return { judgeFailed: all.filter(r => !ok(r)).map(r => r.id), audited: audits.filter(Boolean) }