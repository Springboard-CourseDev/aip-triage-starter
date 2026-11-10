# TRI-15: Use one severity scale in the app

- Status: done (2026-11-10)
- Reported by: Tomasz Brennan
- Created: 2026-03-23

## What we need

The app shows two severity scales. `triage list` and `triage label` print
P1 to P4. `triage show` and `triage report` print critical, high, medium and
low. The keyword rules return P levels and the newer code converts them.
People on the support team keep asking which one is right, and every new
piece of code has to convert between them.

Decision 0002 said new code uses the named levels. Let's finish that inside
the app.

## Acceptance criteria

- [x] The keyword rules return named levels.
- [x] Every command prints severity as critical, high, medium or low.
- [x] Only `triage/severity.py` knows about the mapping to P1 to P4.
- [x] The data files are not edited. The archive keeps its P levels and is
      converted when read.
- [x] Tests pass, and tests that check P levels are updated where the
      behavior is meant to change.
- [x] Nothing that other teams depend on changes.
