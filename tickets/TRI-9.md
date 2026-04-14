# TRI-9: Finish moving the older modules to data classes

- Status: open, paused
- Reported by: Odile Varga
- Created: 2026-04-14

## What we need

Decision 0002 moved new code to `Issue`, `Labels` and named severity levels.
`cli`, `store`, `rules`, `duplicates` and `export` still pass dictionaries,
and they are left out of the type check. Every new feature has to convert
back and forth at the edges, and the old modules have fewer tests.

We paused this in April to work on the support team's requests. Pick it up
one module at a time.

## Acceptance criteria

- [ ] Each moved module takes and returns `Issue` or `Labels` instead of
      dictionaries.
- [ ] Each moved module is removed from the `ignore_errors` list in
      `pyproject.toml` and passes `make typecheck`.
- [ ] Each moved module has tests for its main paths.
- [ ] Command output does not change, apart from fixes agreed in a ticket.
- [ ] The CSV export output is byte for byte the same on the sample data.
