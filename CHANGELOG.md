# Changelog

## Unreleased

- All commands use the named severity levels (TRI-15).
- Updated pytest to 9.2.0, mypy to 2.4.1 and uv to 0.13.6.

## 0.4.0 (2026-11-03)

- Added `triage/llm.py` with the `ModelClient` interface and
  `FakeModelClient` for tests (decision 0003). Nothing calls a model yet.
- `triage doctor` reports which API key variables are set (TRI-11).
- Added the read-only docs server in `tools/` for coding tools.
- Recently closed issues moved to `data/recent_issues.json`. No search
  covers them (see `docs/data.md`).

## 0.3.0 (2026-07-20)

- Added `triage doctor`.
- `triage label <id> --apply` saves the rule labels to an open issue.
- Docs page for each module, decision records and the `tickets/` folder.
- Moved to uv with a lockfile and a 7-day release-age wait.

## 0.2.0 (2026-02-16)

- Added `Issue` and `Labels` data classes and the named severity levels
  (decision 0002).
- `triage show` and `triage report` use the data classes.
- The CSV export keeps P1 to P4 (decision 0001).

## 0.1.1 (2025-11-10)

- Fixed `triage export` writing an empty file when given `-o`.

## 0.1.0 (2025-10-20)

- First release: `list`, `show`, `label`, `duplicates`, `report` and
  `export`.
