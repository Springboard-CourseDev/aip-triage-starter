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

- Named levels: everywhere in the app, and the recent data.
- P1 to P4: only the archive data, which is converted when it is read.

TRI-15 moved the rest of the app to the named levels.
