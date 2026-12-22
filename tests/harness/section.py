"""section.py COMMIT N IDS -> builds maps sNr1 (sonnet 1), sNr2 (sonnet 2,3), sNr3 (haiku 1); prints the workflow args."""
import json, random, sys
from mkmap import HERE, REPO, build, scenarios
c, n, ids = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
sc = scenarios()
r = [build(c, f's{n}r1', 'sonnet', [1], ids, sc), build(c, f's{n}r2', 'sonnet', [2, 3], ids, sc), build(c, f's{n}r3', 'haiku', [1], ids, sc)]
items = [{'id': m['id'], 'model': m['model'], 'round': k + 1} for k, rows in enumerate(r) for m in rows]
for it in random.sample(items, max(3, round(len(items) * 0.15))): it['audit'] = True
open(f'{HERE}/commit.txt', 'w').write(c + '\n')
print(json.dumps({'run': f'{REPO}/tests/runs/{c}', 'scratch': HERE, 'repo': REPO, 'items': items}))
