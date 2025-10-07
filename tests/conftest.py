def make_issue(issue_id=1, title="Something", body="", **extra):
    issue = {
        "id": issue_id,
        "title": title,
        "body": body,
        "author": "tester",
        "created": "2026-01-01",
        "closed": None,
        "state": "open",
        "labels": None,
        "resolution": None,
    }
    issue.update(extra)
    return issue

