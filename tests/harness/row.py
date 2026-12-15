"""row.py SECTION ROUND MODEL PASSED FAILED APPROVED TOKENS -> appends a tests/log.md row with today's date and run/commit.txt."""
import datetime, os, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# Judge briefs and maps hold the rubrics, so they live outside the repo, where no writer reads.
HERE = os.environ.get('STEPHEN_WORK') or sys.exit('set STEPHEN_WORK to a folder outside the repo')
assert not os.path.abspath(HERE).startswith(REPO + os.sep), 'STEPHEN_WORK must be outside the repo'
for d in ('judge', 'verdicts', 'audits'): os.makedirs(f'{HERE}/{d}', exist_ok=True)
c = open(f'{HERE}/commit.txt').read().strip()
d = datetime.date.today(); date = f'{d.day} {d.strftime("%b %Y")}'
a = sys.argv[1:]
row = f"| {date} | `{c}` | {a[0]} | {a[1]} | {a[2]} | {a[3]} | {a[4]} | {a[5]} | {a[6]} |\n"
open(f'{REPO}/tests/log.md', 'a', encoding='utf-8').write(row)
