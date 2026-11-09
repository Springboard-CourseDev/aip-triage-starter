"""Keyword rules that label an issue.

label() returns a dict like
    {"type": "bug", "severity": "high", "component": "sync", "matched": [...]}
Severity uses the named levels (critical, high, medium, low). Rules are
checked in order and the first match wins.
"""

from triage.severity import Severity

QUESTION_WORDS = ["how do i", "how can i", "is there", "is it possible", "where is", "what does"]

FEATURE_WORDS = [
    "feature request",
    "please add",
    "would be nice",
    "would love",
    "would be great",
    "add support",
    "add an option",
]

BUG_WORDS = [
    "crash",
    "error",
    "broken",
    "fails",
    "failed",
    "doesn't work",
    "not working",
    "wrong",
    "missing",
    "lost",
    "stuck",
]

# critical words first. Anything else that looks like a bug is medium.
P1_WORDS = ["data loss", "lost", "deleted", "disappear", "security", "corrupt"]
P2_WORDS = ["crash", "can't", "cannot", "unable", "every time", "fails"]

COMPONENT_WORDS = [
    ("sync", ["sync", "conflict", "offline", "devices"]),
    ("search", ["search", "filter", "find", "sort", "tag"]),
    ("export", ["export", "pdf", "print", "import", "backup", "html"]),
    ("accounts", ["log in", "login", "sign in", "sign-in", "password", "account", "subscription", "email"]),
    ("mobile", ["android", "iphone", "ipad", "mobile", "phone", "widget"]),
    ("editor", ["editor", "typing", "cursor", "paste", "table", "font", "undo", "markdown"]),
]
DEFAULT_COMPONENT = "editor"


def _first_match(text, words):
    for w in words:
        if w in text:
            return w
    return None


def label_type(issue):
    title = issue["title"].strip().lower()
    text = title + "\n" + issue["body"].lower()
    if title.endswith("?"):
        return "question", "title ends with ?"
    w = _first_match(text, QUESTION_WORDS)
    if w:
        return "question", w
    w = _first_match(text, FEATURE_WORDS)
    if w:
        return "feature request", w
    w = _first_match(text, BUG_WORDS)
    if w:
        return "bug", w
    return "bug", None


def label_severity(issue, issue_type):
    if issue_type != "bug":
        return Severity.LOW.value, None
    text = (issue["title"] + "\n" + issue["body"]).lower()
    w = _first_match(text, P1_WORDS)
    if w:
        return Severity.CRITICAL.value, w
    w = _first_match(text, P2_WORDS)
    if w:
        return Severity.HIGH.value, w
    return Severity.MEDIUM.value, None


def label_component(issue):
    text = (issue["title"] + "\n" + issue["body"]).lower()
    for component, words in COMPONENT_WORDS:
        w = _first_match(text, words)
        if w:
            return component, w
    return DEFAULT_COMPONENT, None


def label(issue: dict) -> dict:
    issue_type, type_word = label_type(issue)
    severity, severity_word = label_severity(issue, issue_type)
    component, component_word = label_component(issue)
    matched = []
    for w in (type_word, severity_word, component_word):
        if w and w not in matched:
            matched.append(w)
    return {
        "type": issue_type,
        "severity": severity,
        "component": component,
        "matched": matched,
    }
