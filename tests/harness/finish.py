"""finish.py N COMMIT -> collects verdicts/audits, runs tests/check.py per round and for the audit."""
import json, os, subprocess, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# Judge briefs and maps hold the rubrics, so they live outside the repo, where no writer reads.
HERE = os.environ.get('STEPHEN_WORK') or sys.exit('set STEPHEN_WORK to a folder outside the repo')
assert not os.path.abspath(HERE).startswith(REPO + os.sep), 'STEPHEN_WORK must be outside the repo'
for d in ('judge', 'verdicts', 'audits'): os.makedirs(f'{HERE}/{d}', exist_ok=True)
n, c = sys.argv[1], sys.argv[2]
def res(sub, ids):
    out = []
    for i in ids:
        f = f'{HERE}/{sub}/{i}.json'
        if os.path.exists(f): out.append({'id': i, 'verdict': json.load(open(f))})
    return out
allmap = []
for r in ('r1', 'r2', 'r3'):
    mp = f'{HERE}/s{n}{r}.map.json'; rows = json.load(open(mp)); allmap += rows
    rs = res('verdicts', [m['id'] for m in rows])
    json.dump({'result': rs}, open(f'{HERE}/s{n}{r}.res.json', 'w'))
    o = subprocess.run(['python3', f'{REPO}/tests/check.py', c, mp, f'{HERE}/s{n}{r}.res.json'], capture_output=True, text=True)
    lines = o.stdout.splitlines() + o.stderr.splitlines()
    print(f"s{n}{r}: {sum('PASS' in l for l in lines)} of {len(lines)} (written {sum(os.path.exists(f'{REPO}/tests/runs/{c}/blind/{m[chr(105)+chr(100)]}.md') for m in rows)})")
    for l in lines:
        if 'PASS' not in l: print('  ', l)
json.dump(allmap, open(f'{HERE}/s{n}all.map.json', 'w'))
au = res('audits', [m['id'] for m in allmap])
if au:
    json.dump({'result': au}, open(f'{HERE}/s{n}a.res.json', 'w'))
    o = subprocess.run(['python3', f'{REPO}/tests/check.py', c, f'{HERE}/s{n}all.map.json', f'{HERE}/s{n}a.res.json', 'audit'], capture_output=True, text=True)
    lines = o.stdout.splitlines() + o.stderr.splitlines()
    print(f"s{n}a: {sum('PASS' in l for l in lines)} of {len(lines)} (written {len(au)})")
    for l in lines:
        if 'PASS' not in l: print('  ', l)
