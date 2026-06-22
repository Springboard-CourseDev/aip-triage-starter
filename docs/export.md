# export: the CSV export

Code: `triage/export.py`. One of the older modules.

`write_csv(issues, out)` writes one row per issue to a file-like object.
`to_rows(issues)` returns the rows as dictionaries. Each row uses the
issue's saved labels if it has them, and the keyword rules otherwise.

Columns, in this order:

```
id,title,type,priority,component,author,created
```

`priority` is always `P1` to `P4`, whatever scale the labels came in.

The support team's weekly script reads this file. It matches on the column
names and on the values `P1` to `P4`. Do not rename, reorder or remove
columns, and do not change the priority values. See
[decision 0001](decisions/0001-csv-export-keeps-p1-p4.md). Adding a column at
the end is fine, but tell the support team first.
