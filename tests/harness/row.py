"""row.py SECTION ROUND MODEL PASSED FAILED APPROVED TOKENS -> appends a tests/log.md row with today's date and run/commit.txt."""
import datetime, sys
from mkmap import HERE, REPO
c = open(f'{HERE}/commit.txt').read().strip()
d = datetime.date.today(); date = f'{d.day} {d.strftime("%b %Y")}'
a = sys.argv[1:]
row = f"| {date} | `{c}` | {a[0]} | {a[1]} | {a[2]} | {a[3]} | {a[4]} | {a[5]} | {a[6]} |\n"
open(f'{REPO}/tests/log.md', 'a', encoding='utf-8').write(row)
