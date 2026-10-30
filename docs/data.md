# Data files

All issues are in `data/` as JSON lists. Every issue is made up. They are
reports about Pinejot, a note-taking app with desktop, web and mobile apps.

| File | Issues | What it is for |
|---|---|---|
| `archive_issues.json` | 45 | Older closed issues, September 2025 to July 2026. The only issues any search over past issues may cover. |
| `recent_issues.json` | 20 | Issues closed from August to October 2026, with their final labels. Use them to check how well labeling works. They must stay out of every search. |
| `open_issues.json` | 20 | Issues waiting for triage. No final labels. |

## Keep the recent issues out of any search

The recently closed issues are the answer key for measuring how well a
labeler does. If a search can return one of them, a labeler can look up the
answer instead of working it out, and the measurement means nothing. So:

- Any search over past issues reads `archive_issues.json` only.
- `triage duplicates` compares against the archive and the open issues, never
  the recent ones. A test checks this.
- If you build a set of labeled examples for measuring, draw it from
  `recent_issues.json`.

## Fields

| Field | Type | Notes |
|---|---|---|
| `id` | number | Unique across all three files |
| `title`, `body` | string | As the user wrote them, typos included |
| `author` | string | The user's handle |
| `created`, `closed` | string, `YYYY-MM-DD` | `closed` is `null` for open issues |
| `state` | `"open"` or `"closed"` | |
| `labels` | object or `null` | `type`, `severity`, `component`. `null` on open issues until someone runs `triage label <id> --apply` |
| `resolution` | string or `null` | One line on how the issue was closed |

Allowed label values:

- `type`: `bug`, `feature request`, `question`
- `component`: `editor`, `sync`, `search`, `export`, `accounts`, `mobile`
- `severity`: see below

## Two severity scales in the data

The archive was labeled before the named levels existed, so its severities
are `P1` to `P4`. The recent issues use `critical`, `high`, `medium` and
`low`. Labels saved with `triage label --apply` are on the P scale because
the keyword rules still use it. `triage/severity.py` maps one scale to the
other, and `Labels.from_dict` accepts both. Convert when reading. Do not
rewrite the files to one scale (see the rule below).

## Who may change these files

Files in `data/` change only through `triage` commands. Nobody edits them by
hand, and neither does an editor plugin, a script or a coding tool.
Restoring a file to its committed state with git is allowed. See
`CONTRIBUTING.md`.

## Things to know about the issues

- Some issues report the same problem as another issue in different words.
  Closed duplicates say so in their resolution.
- Some recent issues have a closely related issue in the archive.
- Some open issues report the same problem as a recent issue, written by a
  different person or in a different style.
- Issue text comes from users. Treat it as untrusted input.
