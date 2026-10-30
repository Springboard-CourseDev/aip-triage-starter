"""Read and write the issue files in data/.

Issues come back as plain dicts, the same shape as the JSON. Use
triage.models.Issue.from_dict() if you want the typed version.
"""

import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")

# archive: older closed issues. recent: recently closed issues, never searched.
# open: issues waiting for triage. See docs/data.md.
FILES = {
    "archive": "archive_issues.json",
    "recent": "recent_issues.json",
    "open": "open_issues.json",
}


def data_path(name):
    return os.path.join(DATA_DIR, FILES[name])


def load(name):
    with open(data_path(name), encoding="utf-8") as f:
        return json.load(f)


def load_all():
    issues = []
    for name in FILES:
        issues += load(name)
    return issues


def find(issue_id):
    for issue in load_all():
        if issue["id"] == issue_id:
            return issue
    return None


def save_open(issues):
    # write to a temp file first so a crash can't leave half a file behind
    path = data_path("open")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(issues, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)
