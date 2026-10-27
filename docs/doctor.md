# doctor: the setup check

Code: `triage/doctor.py`. One of the newer modules. Run it with
`uv run triage doctor`.

| Check | Passes when | Required |
|---|---|---|
| Python version | 3.12 or newer | yes |
| Dependencies | `mcp`, `pytest` and `mypy` are installed | yes |
| Data files | all three files in `data/` exist and are valid JSON | yes |
| Practice .env file | `.env` exists | yes |

The `.env` check only looks at whether the file exists. Nothing in the
application reads `.env`.

Each check is a function that returns a `Check`. To add one, write the
function, add it to `run_checks()`, and add a test in `tests/test_doctor.py`.
