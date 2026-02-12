"""Summary report of the open issues.

Counts open issues by type, severity and component, and lists the oldest
ones. Uses the data classes and the named severity levels.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from datetime import date

from triage.models import COMPONENTS, Issue, IssueType, Labels
from triage.severity import Severity

OLDEST_COUNT = 5


@dataclass
class Report:
    total: int
    by_type: Counter[str] = field(default_factory=Counter)
    by_severity: Counter[str] = field(default_factory=Counter)
    by_component: Counter[str] = field(default_factory=Counter)
    oldest: list[Issue] = field(default_factory=list)


def build_report(issues: Sequence[Issue], labels: Mapping[int, Labels]) -> Report:
    """Build a report for the given open issues.

    `labels` maps each issue id to the labels to count it under. Issues
    without an entry are counted in the total only.
    """
    report = Report(total=len(issues))
    for issue in issues:
        found = labels.get(issue.id)
        if found is None:
            continue
        report.by_type[found.type.value] += 1
        report.by_severity[found.severity.value] += 1
        report.by_component[found.component] += 1
    report.oldest = sorted(issues, key=lambda i: (i.created, i.id))[:OLDEST_COUNT]
    return report


def format_report(report: Report, today: date) -> str:
    lines = [f"Open issues: {report.total}", ""]
    lines += _section("By type", report.by_type, [t.value for t in IssueType])
    lines += _section("By severity", report.by_severity, [s.value for s in Severity])
    lines += _section("By component", report.by_component, list(COMPONENTS))
    lines.append("Oldest open issues:")
    for issue in report.oldest:
        age = (today - issue.created).days
        lines.append(f"  #{issue.id:<5} {age:>3} days  {issue.title}")
    return "\n".join(lines)


def _section(heading: str, counts: Counter[str], order: list[str]) -> list[str]:
    lines = [f"{heading}:"]
    for key in order:
        lines.append(f"  {key:<16} {counts.get(key, 0):>3}")
    lines.append("")
    return lines
