# store: reading and writing data/

Code: `triage/store.py`. One of the older modules: it returns plain
dictionaries in the same shape as the JSON. See [data.md](data.md) for the
files and fields.

| Function | What it does |
|---|---|
| `load(name)` | Returns the list of issues in one file. `name` is `"archive"`, `"recent"` or `"open"`. |
| `load_all()` | All three files in one list, archive first. |
| `find(issue_id)` | The issue with that id from any file, or `None`. |
| `save_open(issues)` | Writes the full list back to `open_issues.json`. It writes a temporary file first and then renames it, so a crash cannot leave half a file. |
| `data_path(name)` | The path of one file. |

`DATA_DIR` is the `data/` folder next to the package. Tests point it at a
copy with the `data_copy` fixture in `tests/conftest.py`, so they never
change the real files.

Only `save_open` writes, and only `triage label --apply` calls it. There is
no way to write the archive or the recent file, on purpose.

To get typed issues, pass each dictionary to `Issue.from_dict` (see
[models.md](models.md)).
