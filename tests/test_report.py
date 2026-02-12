from datetime import date

from triage.models import Issue, IssueType, Labels
from triage.report import build_report, format_report
from triage.severity import Severity


def _issue(issue_id: int, created: str) -> Issue:
    return Issue(
        id=issue_id,
        title=f"Issue {issue_id}",
        body="",
        author="a",
        created=date.fromisoformat(created),
        state="open",
    )


def test_counts_by_label() -> None:
    issues = [_issue(1, "2026-11-01"), _issue(2, "2026-11-02"), _issue(3, "2026-11-03")]
    labels = {
        1: Labels(IssueType.BUG, Severity.HIGH, "sync"),
        2: Labels(IssueType.BUG, Severity.LOW, "sync"),
        3: Labels(IssueType.QUESTION, Severity.LOW, "editor"),
    }
    report = build_report(issues, labels)
    assert report.total == 3
    assert report.by_type == {"bug": 2, "question": 1}
    assert report.by_severity == {"high": 1, "low": 2}
    assert report.by_component == {"sync": 2, "editor": 1}


def test_issue_without_labels_counts_in_total_only() -> None:
    report = build_report([_issue(1, "2026-11-01")], {})
    assert report.total == 1
    assert sum(report.by_type.values()) == 0


def test_oldest_first_and_limited_to_five() -> None:
    issues = [_issue(i, f"2026-10-{10 - i:02d}") for i in range(1, 8)]
    report = build_report(issues, {})
    assert [i.id for i in report.oldest] == [7, 6, 5, 4, 3]


def test_format_uses_named_levels_and_ages() -> None:
    issues = [_issue(1, "2026-11-01")]
    labels = {1: Labels(IssueType.BUG, Severity.CRITICAL, "sync")}
    text = format_report(build_report(issues, labels), today=date(2026, 11, 11))
    assert "critical" in text
    assert "P1" not in text
    assert "#1      10 days  Issue 1" in text
