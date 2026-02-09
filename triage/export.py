"""CSV export of open issues.

The support team's weekly script reads this file, so the columns and the
P1 to P4 priority values must not change. See
docs/decisions/0001-csv-export-keeps-p1-p4.md before touching it.
"""

import csv

from triage import rules
from triage.severity import parse_severity, to_priority

COLUMNS = ["id", "title", "type", "priority", "component", "author", "created"]


def to_rows(issues):
    rows = []
    for issue in issues:
        # saved labels win; otherwise use what the keyword rules say
        labels = issue.get("labels") or rules.label(issue)
        rows.append(
            {
                "id": issue["id"],
                "title": issue["title"],
                "type": labels["type"],
                # saved labels can be on either scale; the CSV is always P1-P4
                "priority": to_priority(parse_severity(labels["severity"])),
                "component": labels["component"],
                "author": issue["author"],
                "created": issue["created"],
            }
        )
    return rows


def write_csv(issues, out):
    writer = csv.DictWriter(out, fieldnames=COLUMNS)
    writer.writeheader()
    for row in to_rows(issues):
        writer.writerow(row)
