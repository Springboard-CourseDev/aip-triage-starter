# cli: the triage command

Code: `triage/cli.py`. Installed as the `triage` command by `uv sync`. Run it
with `uv run triage <command>`, or `triage <command>` inside the activated
virtual environment.

| Command | What it does |
|---|---|
| `triage list [open\|recent\|archive\|all]` | One line per issue: id, state, type, priority, component, title. Open issues show the keyword rules' labels; closed issues show their final labels. Default: `open`. |
| `triage show <id>` | The full issue, with labels on the named scale and the P scale. |
| `triage label <id>` | Runs the keyword rules on one issue and shows which keywords matched. For a closed issue it also prints the final labels, so the two can be compared. |
| `triage label <id> --apply` | Same, then saves the labels to that issue in `data/open_issues.json`. Open issues only. This changes a file that git tracks, and `list`, `report` and `export` then show the saved labels. To undo it, run `git restore data/open_issues.json`. |
| `triage duplicates <id>` | Lists likely duplicates from the archive and the open issues. |
| `triage report` | Counts of open issues by type, severity and component, and the five oldest. |
| `triage export [-o FILE]` | CSV of the open issues for the support team. Prints to the terminal unless `-o` is given. |
| `triage doctor` | The setup check. Exits with 1 if a required check fails. |

Each command is a `cmd_<name>(args)` function, and `build_parser()` wires
them to argparse. To add a command, write a `cmd_` function and add a
subparser for it in `build_parser()`.

Most commands still work on dictionaries from `store`. `show` and `report`
convert to the data classes first. `list` and `label` print severity on the
P scale; `show` and `report` print the named levels. TRI-15 is about that.

Exit codes: 0 for success, 1 for an unknown id or a failed check, 2 for bad
arguments (from argparse).
