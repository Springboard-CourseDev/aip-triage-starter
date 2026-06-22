# models: Issue and Labels

Code: `triage/models.py`. One of the newer modules. Checked with
`mypy --strict`.

- `IssueType`: `bug`, `feature request`, `question`.
- `COMPONENTS`: the six allowed components.
- `Labels(type, severity, component)`: frozen. Raises `ValueError` for a
  component that is not in `COMPONENTS`. `Labels.from_dict(d)` accepts a
  severity on either scale (`"P2"` or `"high"`) and stores the named level.
- `Issue(...)`: frozen, one field per JSON field, with dates as
  `datetime.date`. `Issue.from_dict(d)` converts a dictionary from `store`.
  `issue.is_open` is true for open issues.

There is no `to_dict` yet, because nothing writes data classes back to disk.
`triage label --apply` still writes the dictionary from `rules`.

## Why two shapes

Decision [0002](decisions/0002-typed-data-classes.md) moved new code to
data classes. The older modules have not moved yet. TRI-9 tracks that work.
Until it is done, convert at the edge: take dictionaries from `store`, call
`Issue.from_dict`, and work with `Issue` from there on.
