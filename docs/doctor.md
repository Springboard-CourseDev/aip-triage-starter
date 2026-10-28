# doctor: the setup check

Code: `triage/doctor.py`. One of the newer modules. Run it with
`uv run triage doctor`.

| Check | Passes when | Required |
|---|---|---|
| Python version | 3.12 or newer | yes |
| Dependencies | `mcp`, `pytest` and `mypy` are installed | yes |
| Data files | all three files in `data/` exist and are valid JSON | yes |
| API key variables | always; it only reports which are set | no |
| Practice .env file | `.env` exists | yes |

The API key check prints `set` or `not set` for `GEMINI_API_KEY`,
`ANTHROPIC_API_KEY`, `OPENAI_API_KEY` and `TRIAGE_MODEL`. It never prints the
value of any of them. No key is needed to run the tool or the tests.

The `.env` check only looks at whether the file exists. Nothing in the
application reads `.env`.

Each check is a function that returns a `Check`. To add one, write the
function, add it to `run_checks()`, and add a test in `tests/test_doctor.py`.
