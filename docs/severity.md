# severity: the two scales

Code: `triage/severity.py`. One of the newer modules.

| Named level | Old scale |
|---|---|
| `critical` | `P1` |
| `high` | `P2` |
| `medium` | `P3` |
| `low` | `P4` |

- `Severity`: the named levels, as a string enum.
- `from_priority("P2")` returns `Severity.HIGH`.
- `to_priority(Severity.HIGH)` returns `"P2"`.
- `parse_severity(value)` accepts either scale, in any letter case, and
  returns a `Severity`. It raises `ValueError` for anything else.

This module is the only place that should know how the scales line up. If
code needs to convert, it calls these functions.

Where each scale is used today:

- P1 to P4: `rules`, `list`, `label`, the archive data, and the CSV export.
- Named levels: `models`, `report`, `show`, and the recent data.

The CSV export keeps P1 to P4 on purpose. See
[decision 0001](decisions/0001-csv-export-keeps-p1-p4.md). TRI-15 asks for
one scale inside the app.
