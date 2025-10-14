"""CSV export of open issues.

The support team's weekly script reads this file. Don't change the columns
without asking them.
"""

import csv

from triage import rules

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
                "priority": labels["severity"],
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
