# 0001: The CSV export keeps P1 to P4

- Date: 2026-02-02
- Status: accepted
- Decided by: Odile Varga, Tomasz Brennan, Priya Halvorsen

## Context

We are adding named severity levels (critical, high, medium, low) for new
code, see [0002](0002-typed-data-classes.md). The CSV from `triage export`
has used P1 to P4 since October 2025.

The support team runs a script every Monday that reads the CSV. It sorts and
routes issues by the `priority` column and matches the exact strings `P1`,
`P2`, `P3` and `P4`. That script is theirs, not ours, and they do not have
time to change it this year. A row with any other value is dropped without
an error, so a change on our side would not be noticed until someone asked
where their issues went.

## Decision

The `priority` column in the CSV export stays on the P1 to P4 scale, using
the mapping in `triage/severity.py`, whatever scale the rest of the code
uses. The column names and their order stay the same.

## Consequences

- `triage/export.py` converts to P1 to P4 when it writes, so labels can be
  on either scale.
- `tests/test_export.py` checks the header and the priority values. A change
  that breaks these tests breaks the support team's script.
- If the app moves to named levels everywhere, the export still converts.
- If the support team ever updates their script, we write a new decision
  record before changing the export.
