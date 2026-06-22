# The open-issue summary

Code: `triage/report.py`. One of the newer modules.

- `build_report(issues, labels)` takes a list of `Issue` and a mapping from
  issue id to `Labels`, and returns a `Report` with the total, counts by
  type, severity and component, and the five oldest issues.
- `format_report(report, today)` turns it into the text that
  `triage report` prints. `today` is passed in so tests get a fixed date.

The summary uses the named severity levels. Issues with no entry in
`labels` count in the total only.

`triage report` builds the labels from the saved labels where an issue has
them, and from the keyword rules otherwise.
