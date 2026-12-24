"""Check one round: copy blind outputs to their plan names, verify judge quotes, lint, write verdict files.
Usage: check.py COMMIT MAP.json RESULTS.json [SUFFIX]
  MAP.json      list of {id, scenario, model, attempt, rubric, lint_ignore?, no_lint?}; kept outside the run folder so judges stay blind
  RESULTS.json  the workflow output, {"result": [{id, verdict: {lines: [{rubric_line, pass, quote, reason}]}}]}
  SUFFIX        "verdict" (default) or "audit"; an audit copies no output and runs no lint"""
import json, os, shutil, subprocess, sys
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN = f'{REPO}/tests/runs/{sys.argv[1]}'
MAP = {m['id']: m for m in json.load(open(sys.argv[2]))}
SUFFIX = sys.argv[4] if len(sys.argv) > 4 else 'verdict'
MAX_WORDS = {'S38': 199, 'S86': 60, 'S87': 70, 'S89': 500}
for r in json.load(open(sys.argv[3]))['result']:
    m = MAP[r['id']]; name = f"{m['scenario']}-{m['model']}-{m['attempt']}"
    src = f"{RUN}/blind/{r['id']}.md"
    if not os.path.exists(src):
        print(f"{name}: NO OUTPUT FILE"); continue
    dst = f"{RUN}/{name}.md"
    if SUFFIX == 'verdict': shutil.copyfile(src, dst)
    reply = src[:-3] + '.reply.md'  # what the writer would say to the user; some rubric lines judge it
    if SUFFIX == 'verdict' and os.path.exists(reply): shutil.copyfile(reply, f"{RUN}/{name}.reply.md")
    doc_text = open(dst, encoding='utf-8').read()
    words = len(doc_text.split())
    limit = MAX_WORDS.get(m['scenario'])
    over = f"{words} > {limit}" if limit is not None and words > limit else None
    lines = [l.strip() for f in (dst, f"{RUN}/{name}.reply.md") if os.path.exists(f) for l in open(f).read().splitlines()]
    lint = subprocess.run(['python3', REPO + '/skills/writing/lint.py', dst], capture_output=True, text=True)
    hits = [] if m.get('no_lint') else [h for h in lint.stdout.splitlines() if not (m.get('lint_ignore') and m['lint_ignore'] in h)]
    v = r.get('verdict') or {'lines': []}
    out, void, fails = [f"# Verdict: {name} (blind id {r['id']}, {SUFFIX}, judge: Opus)\n"], [], []
    seen = {x['rubric_line'] for x in v['lines']}
    missing = [i + 1 for i in range(len(m['rubric'])) if i + 1 not in seen]
    for x in v['lines']:
        q = x['quote'].strip()
        found = bool(q) and any(q in l for l in lines)
        if not found: void.append(x['rubric_line'])
        elif not x['pass']: fails.append(x['rubric_line'])
        out.append(f"- Line {x['rubric_line']}: {'pass' if x['pass'] else 'FAIL'}; quote {'found' if found else 'NOT IN FILE (void)'}\n  - Rubric: {m['rubric'][x['rubric_line'] - 1]}\n  - Quote: `{x['quote']}`\n  - Reason: {x['reason']}")
    out.append(f"\nLint hits counted: {len(hits)}\n```\n{lint.stdout.strip()}\n```")
    if over: out.append(f"\nWord limit: FAIL ({over})")
    open(f"{RUN}/{name}.{SUFFIX}.md", 'w').write('\n'.join(out) + '\n')
    status = 'PASS' if not (fails or void or missing or hits or over) else 'FAIL'
    print(f"{name}: {status}  rubric-fails={fails} void={void} unjudged={missing} lint={len(hits)} words={words}" + (f" over={over}" if over else ""))
