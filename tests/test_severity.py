import pytest

from triage.severity import Severity, from_priority, parse_severity, to_priority


@pytest.mark.parametrize(
    ("priority", "severity"),
    [
        ("P1", Severity.CRITICAL),
        ("P2", Severity.HIGH),
        ("P3", Severity.MEDIUM),
        ("P4", Severity.LOW),
    ],
)
def test_scales_map_both_ways(priority: str, severity: Severity) -> None:
    assert from_priority(priority) == severity
    assert to_priority(severity) == priority


def test_parse_accepts_either_scale() -> None:
    assert parse_severity("p2") == Severity.HIGH
    assert parse_severity(" High ") == Severity.HIGH


@pytest.mark.parametrize("value", ["P5", "P0", "urgent", ""])
def test_parse_rejects_unknown_values(value: str) -> None:
    with pytest.raises(ValueError):
        parse_severity(value)
