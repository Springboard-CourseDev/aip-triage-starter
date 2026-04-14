"""Typed data classes for issues and their labels.

New code should use these. The older modules (store, rules, duplicates,
export and most of cli) still pass plain dictionaries around, so
`Issue.from_dict` converts at the boundary. Moving the rest over is TRI-9.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from enum import StrEnum
from typing import Any

from triage.severity import Severity, parse_severity


class IssueType(StrEnum):
    BUG = "bug"
    FEATURE_REQUEST = "feature request"
    QUESTION = "question"


COMPONENTS: tuple[str, ...] = ("editor", "sync", "search", "export", "accounts", "mobile")


@dataclass(frozen=True)
class Labels:
    type: IssueType
    severity: Severity
    component: str

    def __post_init__(self) -> None:
        if self.component not in COMPONENTS:
            raise ValueError(
                f"unknown component {self.component!r}, expected one of {', '.join(COMPONENTS)}"
            )

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Labels:
        """Build labels from a dictionary. Severity may be on either scale."""
        return cls(
            type=IssueType(data["type"]),
            severity=parse_severity(str(data["severity"])),
            component=data["component"],
        )


@dataclass(frozen=True)
class Issue:
    id: int
    title: str
    body: str
    author: str
    created: date
    state: str
    labels: Labels | None = None
    resolution: str | None = None
    closed: date | None = None

    @property
    def is_open(self) -> bool:
        return self.state == "open"

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Issue:
        labels = data.get("labels")
        closed = data.get("closed")
        return cls(
            id=int(data["id"]),
            title=data["title"],
            body=data["body"],
            author=data["author"],
            created=date.fromisoformat(data["created"]),
            state=data["state"],
            labels=Labels.from_dict(labels) if labels else None,
            resolution=data.get("resolution"),
            closed=date.fromisoformat(closed) if closed else None,
        )
