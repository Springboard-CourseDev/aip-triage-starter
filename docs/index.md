# Docs

Start with the README for setup. These pages describe each part of the code.

## Modules

| Page | Code | What it covers |
|---|---|---|
| [cli.md](cli.md) | `triage/cli.py` | The `triage` command and each subcommand |
| [store.md](store.md) | `triage/store.py` | Reading and writing the JSON files in `data/` |
| [models.md](models.md) | `triage/models.py` | The typed `Issue` and `Labels` data classes |
| [severity.md](severity.md) | `triage/severity.py` | Named severity levels and the P1 to P4 mapping |
| [rules.md](rules.md) | `triage/rules.py` | The keyword rules that label an issue |
| [duplicates.md](duplicates.md) | `triage/duplicates.py` | The duplicate finder |
| [open-issue-counts.md](open-issue-counts.md) | `triage/report.py` | The open-issue summary behind `triage report` |
| [export.md](export.md) | `triage/export.py` | The CSV export |
| [doctor.md](doctor.md) | `triage/doctor.py` | The setup check |
| [llm.md](llm.md) | `triage/llm.py` | The model client interface and the fake client |
| [docs-server.md](docs-server.md) | `tools/docs_server.py` | The read-only docs server for coding tools |

## Other pages

- [data.md](data.md): the three issue files and the rules for each.
- [setup.md](setup.md): dependencies, the lockfile and the 7-day release-age wait.
- [decisions/](decisions/): decision records. Read these before changing the export, the data classes or anything that calls a model.

## Old code and new code

The code is partway through a move from plain dictionaries to typed data
classes (see [decision 0002](decisions/0002-typed-data-classes.md)). The
newer modules are `models`, `severity`, `report`, `doctor`, `llm` and
`tools/docs_server.py`. They use the data classes, the named severity levels,
and pass `mypy --strict`. The older modules are `cli`, `store`, `rules`,
`duplicates` and `export`. They pass dictionaries, use P1 to P4, have fewer
tests, and are left out of the type check until they move over (TRI-9).
