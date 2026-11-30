# Commands

| You type | What it does |
|---|---|
| `tick start "<task>"` | Starts a timer for the task. Stops the running timer first, if there is one. |
| `tick stop` | Stops the running timer and prints its duration. |
| `tick status` | Prints the running timer and its time so far. |
| `tick today` | Lists today's tasks with their durations and the total. |
| `tick week` | Lists the current week, one line per day, and the total. |
| `tick export <YYYY-MM>` | Writes the month's entries as CSV. |
| `tick edit <id>` | Opens the entry in your editor. |
| `tick delete <id>` | Deletes the entry after asking once. |

## Options

| Option | Applies to | What it does |
|---|---|---|
| `--at <HH:MM>` | `start`, `stop` | Uses that time today instead of now. |
| `--client <name>` | `start` | Tags the entry with a client. |
| `--out <file>` | `export` | Writes to the file instead of the terminal. |
| `--group client` | `export` | Adds one subtotal row per client. |
| `--yes` | `delete` | Skips the question. |

## Exit status

| Code | Meaning |
|---|---|
| 0 | The command ran. |
| 1 | The command was wrong: an unknown entry id, a bad date or a bad option. |
| 2 | `stop` or `status` ran with no timer running. |

## Messages

| Message | Cause |
|---|---|
| `no timer running` | `stop` or `status` with nothing started. |
| `unknown entry <id>` | `edit` or `delete` with an id that `today` or `week` does not list. |
| `bad month <text>` | `export` with a month that is not `YYYY-MM`. |
