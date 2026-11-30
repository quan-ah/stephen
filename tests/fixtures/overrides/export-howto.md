# Exporting

## How it works

tick keeps every entry in one file. The export reads that file, picks the entries of the month you name and writes them as CSV. A subtotal is the sum of one client's durations.

## Steps

First run `tick week` to see your entries, then when you are happy run `tick export 2026-10 --out october.csv --group client` and open the file in your spreadsheet app.

## Tips

- You can leave out `--out` to print the CSV in the terminal.
- CSV is a simple text format, which is why every spreadsheet app can open it.
- If tick prints `bad month <text>`, write the month as `YYYY-MM`.
