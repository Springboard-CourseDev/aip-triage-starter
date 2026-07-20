# 0002: Move to typed data classes and named severity levels

- Date: 2026-02-02
- Status: accepted, partly done
- Decided by: Odile Varga, Tomasz Brennan, Priya Halvorsen

## Context

The first version passed issues around as dictionaries straight from the
JSON. Typos in keys (`"serverity"`) and mixed-up scales caused two bugs in
the fall, and nothing caught them before review. New people also found it
hard to tell what fields an issue had without opening the data files.

Severity was P1 to P4. Several people read P1 as the lowest, and the
support team asked for words instead of numbers in the report.

## Decision

- New code uses frozen data classes from `triage/models.py` (`Issue`,
  `Labels`) instead of dictionaries.
- New code uses the named severity levels in `triage/severity.py`. That
  module holds the only mapping to and from P1 to P4.
- Modules that use the data classes are checked with `mypy --strict`.
  Older modules are left out of the type check until they move over.
- Older modules move over one at a time, each with its own tests.
- The data files are not rewritten. `Issue.from_dict` reads either scale.

## Consequences

- For a while the code has two shapes and two scales. Convert at the edge
  with `Issue.from_dict` and `parse_severity`.
- The CSV export is an exception and keeps P1 to P4, see
  [0001](0001-csv-export-keeps-p1-p4.md).

## Status, July 2026

`models`, `severity`, `report` and `doctor` are done. `cli`, `store`,
`rules`, `duplicates` and `export` still use dictionaries and P1 to P4.
The rest of the move stopped when other work took priority. TRI-9 tracks it.
