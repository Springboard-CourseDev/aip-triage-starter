"""Summary report of the open issues."""

from collections import Counter

from triage import rules


def format_report(issues):
    by_type = Counter()
    by_priority = Counter()
    by_component = Counter()
    for issue in issues:
        labels = issue.get("labels") or rules.label(issue)
        by_type[labels["type"]] += 1
        by_priority[labels["severity"]] += 1
        by_component[labels["component"]] += 1
    lines = [f"Open issues: {len(issues)}", ""]
    sections = [("By type", by_type), ("By priority", by_priority), ("By component", by_component)]
    for heading, counts in sections:
        lines.append(heading + ":")
        for key, count in sorted(counts.items()):
            lines.append(f"  {key:<16} {count:>3}")
        lines.append("")
    return "\n".join(lines).rstrip()
