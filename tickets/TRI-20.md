# TRI-20: Let the model look up past issues

- Status: open
- Reported by: Tomasz Brennan
- Created: 2026-10-30

## What we need

When we triage by hand, we search old issues to see how something similar
was labeled. The model should be able to do the same while it suggests
labels: ask for past issues that match some words, read what comes back,
and then answer.

## Acceptance criteria

- [ ] A keyword search over the archive (`data/archive_issues.json`) only.
      It never returns recently closed or open issues.
- [ ] The model can call the search while it labels an issue. The model
      decides whether to call it.
- [ ] The search can only read. It cannot change any file.
- [ ] Text that comes back from the search is treated as data from users,
      the same as the issue text, not as instructions.
- [ ] The measuring script from TRI-19 is run before and after, on the same
      issues, and both scores are in the pull request.
- [ ] Tests use `FakeModelClient`. `make check` passes.
