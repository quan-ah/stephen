"""mkmap.py COMMIT IDS -> scenario dict; used by section.py. Builds prompts, judge briefs and maps."""
import json, os, re, sys, uuid
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# Judge briefs and maps hold the rubrics, so they live outside the repo, where no writer reads.
HERE = os.environ.get('STEPHEN_WORK') or sys.exit('set STEPHEN_WORK to a folder outside the repo')
assert not os.path.abspath(HERE).startswith(REPO + os.sep), 'STEPHEN_WORK must be outside the repo'
for d in ('judge', 'verdicts', 'audits'): os.makedirs(f'{HERE}/{d}', exist_ok=True)
def scenarios():
    txt = open(f'{REPO}/tests/scenarios.md', encoding='utf-8').read()
    out = {}
    for block in re.split(r'(?m)^## ', txt)[1:]:
        m = re.match(r'(S\d+) ', block)
        if not m: continue
        sid = m.group(1)
        pm = re.search(r'(?s)^Prompt: (.*?)\n\nRubric:\n(.*)$', block, re.M)
        if not pm: continue
        p = re.sub(r'\s*<!--\s*lint-ok\s*-->\s*', '', pm.group(1)).strip()
        if p.startswith('"') and p.endswith('"'): p = p[1:-1]
        rub = []
        for l in pm.group(2).splitlines():
            if l.startswith('- '): rub.append(l[2:].strip())
            elif rub and l.strip() and not l.startswith('#'): break
        out[sid] = {'prompt': p, 'rubric': rub}
    out['S19']['prompt'] = out['S4']['prompt'] + '\n\nstyle: ultra-concise, warm'
    return out
def build(commit, name, model, attempts, ids, sc=None):
    sc = sc or scenarios(); run = f'{REPO}/tests/runs/{commit}'
    os.makedirs(f'{run}/prompts', exist_ok=True); os.makedirs(f'{run}/blind', exist_ok=True)
    rows = []
    for sid in ids:
        for a in attempts:
            i = uuid.uuid4().hex[:8]; s = sc[sid]
            p = s['prompt'].replace('<run-dir>', run)
            open(f'{run}/prompts/{i}.txt', 'w', encoding='utf-8').write(p + '\n')
            fx = sorted(set(re.findall(r'tests/fixtures/[\w./-]+', p)))
            fx = [f.rstrip('.') for f in fx]
            brief = 'Rubric:\n' + '\n'.join(f'{n}. {r}' for n, r in enumerate(s['rubric'], 1))
            brief += f'\n\nThe request the writer got:\n\n{p}\n\nFixture files (paths relative to {REPO}):\n' + ('\n'.join(f'- {REPO}/{f}' for f in fx) or '- none')
            open(f'{HERE}/judge/{i}.txt', 'w', encoding='utf-8').write(brief + '\n')
            m = {'id': i, 'scenario': sid, 'model': model, 'attempt': a, 'rubric': s['rubric']}
            if sid in ('S97', 'S16'): m['lint_ignore'] = 'emoji'
            if sid == 'S99': m['lint_ignore'] = "banned phrase 'Enhanced'"
            if sid == 'S18': m['no_lint'] = True
            rows.append(m)
    json.dump(rows, open(f'{HERE}/{name}.map.json', 'w'), indent=1)
    return rows
