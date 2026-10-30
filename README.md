# Pinejot triage

A command-line tool that sorts incoming issue reports for Pinejot, a
note-taking app with desktop, web and mobile versions. It labels each issue
with a type, a severity and a component using keyword rules, finds likely
duplicates, prints a summary and exports a CSV for the support team.

Pinejot, its users and its maintainers are made up. So are all the issues.

This is the starter repo for the course's weekly tasks.

## Set up

In a GitHub codespace, setup runs by itself when the codespace is created.
To run it again, or to set up somewhere else with
[uv](https://docs.astral.sh/uv/) and Python 3.12 installed:

```bash
make setup
```

This installs the dependencies from `uv.lock` and copies `.env.example` to
`.env`. Then check the result:

```bash
uv run triage doctor
```

`uv run` runs a command inside the project's virtual environment (the
`.venv` folder that setup creates), so it uses the Python version and
packages from `uv.lock` with no separate activation step.

No API key is needed to run the tool or the tests.

## Run it

```bash
uv run triage list               # open issues with the keyword rules' labels
uv run triage list recent        # recently closed issues with final labels
uv run triage show 246           # one issue in full
uv run triage label 180          # what the keyword rules say, next to the final labels
uv run triage duplicates 244     # likely duplicates
uv run triage report             # summary of open issues
uv run triage export -o open.csv # CSV for the support team
```

## Check your work

```bash
make test        # pytest
make typecheck   # mypy
make check       # both
```

CI runs the same checks on every push.

## Where things are

| Path | What it is |
|---|---|
| `triage/` | The application. Start with `cli.py`, which has one function per command. |
| `tests/` | pytest tests, one file per module |
| `data/` | The issues, as JSON. See `docs/data.md` before using them. |
| `docs/` | One page per module, plus setup and data. Start at `docs/index.md`. |
| `docs/decisions/` | Decisions the team made and why |
| `tickets/` | Open work, one Markdown file per ticket |
| `tools/docs_server.py` | A read-only MCP server that serves `docs/` and `tickets/` |
| `CONTRIBUTING.md` | The team's rules |
| `AGENTS.md` | Setup and check commands for coding tools |
| `.devcontainer/` | The codespace setup |

The code is partway through a move from dictionaries to typed data classes,
so older and newer modules look different. `docs/index.md` says which is
which.
