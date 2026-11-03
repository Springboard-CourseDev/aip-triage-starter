# Contributing

Rules the team agreed on. If one gets in your way, raise it in a ticket
instead of working around it.

## Data files

- Files in `data/` are never edited directly, by a person or by any tool.
  They change only through `triage` commands, such as
  `triage label <id> --apply`. Restoring a data file to its committed state
  with git (`git restore data/<file>`) is allowed.
- If a change to the data needs a command that does not exist yet, write the
  command first, with a test.
- Never use the recently closed issues in a search, see `docs/data.md`.

## Secrets

- API keys come only from environment variables. Never put a key in a file
  in this repo, in a test, in a log message or in a commit. See
  `docs/decisions/0003-model-client.md`.
- `.env` is a practice file with a fake value. Git ignores it. Do not put
  real values in it.

## Code

- New code uses the data classes in `triage/models.py` and the named
  severity levels. See `docs/decisions/0002-typed-data-classes.md`.
- New modules are added to the type check, not to the `ignore_errors` list.
- Every model call goes through `triage/llm.py`. Tests use
  `FakeModelClient` and never call the network.
- The CSV export keeps its columns and P1 to P4. See
  `docs/decisions/0001-csv-export-keeps-p1-p4.md`.

## Before you open a pull request

- `make check` passes (tests and type check).
- New behavior has a test. Don't change an existing test to make it pass
  unless the behavior it checks is meant to change, and say so in the pull
  request.
- If you add a dependency, use `uv add` and commit `uv.lock` with it.
- Add a line to `CHANGELOG.md` under Unreleased.
- Link the ticket.
