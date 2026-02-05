"""Severity levels and the mapping to the old P1 to P4 scale.

Newer code uses the named levels in `Severity`. Older code, the archive data
and the CSV export use P1 (worst) to P4. This module is the only place that
knows how the two scales line up. See docs/decisions/0001-csv-export-keeps-p1-p4.md
and docs/decisions/0002-typed-data-classes.md.
"""

from __future__ import annotations

from enum import StrEnum


class Severity(StrEnum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


PRIORITY_TO_SEVERITY: dict[str, Severity] = {
    "P1": Severity.CRITICAL,
    "P2": Severity.HIGH,
    "P3": Severity.MEDIUM,
    "P4": Severity.LOW,
}

SEVERITY_TO_PRIORITY: dict[Severity, str] = {
    severity: priority for priority, severity in PRIORITY_TO_SEVERITY.items()
}


def from_priority(priority: str) -> Severity:
    """Turn "P1" to "P4" into a named level. Raises ValueError for anything else."""
    try:
        return PRIORITY_TO_SEVERITY[priority.strip().upper()]
    except KeyError:
        raise ValueError(f"unknown priority {priority!r}, expected P1 to P4") from None


def to_priority(severity: Severity) -> str:
    """Turn a named level into "P1" to "P4"."""
    return SEVERITY_TO_PRIORITY[severity]


def parse_severity(value: str) -> Severity:
    """Accept either scale ("P2" or "high") and return a named level."""
    cleaned = value.strip().lower()
    if cleaned.startswith("p"):
        return from_priority(cleaned)
    try:
        return Severity(cleaned)
    except ValueError:
        raise ValueError(
            f"unknown severity {value!r}, expected one of "
            f"{', '.join(s.value for s in Severity)} or P1 to P4"
        ) from None
