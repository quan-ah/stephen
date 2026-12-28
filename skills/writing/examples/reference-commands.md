# Commands

| You type | What it does |
|---|---|
| `shelf add <url>` | Saves a link to the reading list. Updates the title if the URL is already saved. |
| `shelf done <id>` | Marks an item as read and prints the unread count. |
| `shelf list` | Lists unread links with their ids and tags. |
| `shelf search <word>` | Finds saved links whose title or tag contains the word. |
| `shelf open <id>` | Opens the link in your default browser. |
| `shelf backup <file>` | Writes every saved link to a JSON archive. |
| `shelf tag <id> <name>` | Adds a tag to a saved link. |
| `shelf remove <id>` | Removes a link after asking once. |

## Options

| Option | Applies to | What it does |
|---|---|---|
| `--title <text>` | `add` | Sets the link title instead of fetching it. |
| `--tag <name>` | `add`, `list` | Tags a new link, or filters the list to one tag. |
| `--unread` | `backup` | Includes only unread links in the archive. |
| `--pretty` | `backup` | Indents the JSON output for reading. |
| `--force` | `remove` | Skips the confirmation prompt. |

## Exit status

| Code | Meaning |
|---|---|
| 0 | The command ran. |
| 1 | The command was wrong: an unknown link id, an invalid URL or an unknown option. |
| 2 | `list` or `search` found no matching links. |

## Messages

| Message | Cause |
|---|---|
| `no matching links` | `list` or `search` returned nothing. |
| `unknown link <id>` | `done`, `open`, `tag` or `remove` with an id that `list` does not show. |
| `invalid url <text>` | `add` with text that does not start with `http://` or `https://`. |
