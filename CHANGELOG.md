# Changelog

## Unreleased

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
