from datetime import date

import pytest

from triage import store
from triage.models import Issue, IssueType, Labels
from triage.severity import Severity


def test_closed_issue_with_old_priority() -> None:
    issue = Issue.from_dict(
        {
            "id": 5,
            "title": "Crash",
            "body": "It crashed.",
            "author": "a",
            "created": "2025-10-01",
            "closed": "2025-10-03",
            "state": "closed",
            "labels": {"type": "bug", "severity": "P2", "component": "editor"},
            "resolution": "Fixed.",
        }
    )
    assert issue.labels == Labels(IssueType.BUG, Severity.HIGH, "editor")
    assert issue.closed == date(2025, 10, 3)
    assert not issue.is_open


def test_open_issue_without_labels() -> None:
    issue = Issue.from_dict(
        {
            "id": 6,
            "title": "Question",
            "body": "How?",
            "author": "b",
            "created": "2026-11-01",
            "closed": None,
            "state": "open",
            "labels": None,
            "resolution": None,
        }
    )
    assert issue.is_open
    assert issue.labels is None
    assert issue.closed is None


def test_unknown_component_is_rejected() -> None:
    with pytest.raises(ValueError, match="unknown component"):
        Labels(IssueType.BUG, Severity.LOW, "billing")


def test_unknown_type_is_rejected() -> None:
    with pytest.raises(ValueError):
        Labels.from_dict({"type": "complaint", "severity": "low", "component": "editor"})


@pytest.mark.parametrize("name", ["archive", "recent", "open"])
def test_every_issue_in_the_data_converts(name: str) -> None:
    issues = [Issue.from_dict(raw) for raw in store.load(name)]
    if name == "open":
        assert all(issue.is_open for issue in issues)
    else:
        assert all(issue.labels is not None and issue.resolution for issue in issues)
