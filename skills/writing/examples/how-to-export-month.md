# How to export a month to CSV

You have at least one stopped timer in the month you want.

1. Run `tick export 2026-10 --out october.csv`.

       Wrote 42 entries to october.csv.

2. Open `october.csv` in your spreadsheet app.
3. Check the last row: it holds the month's total.

If the month has a running timer: stop it first with `tick stop`, or the export leaves it out.
If you bill by client: add `--group client` to get one subtotal row per client.

See also: [Commands](commands.md)
