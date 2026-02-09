import csv
import io

from conftest import make_issue

from triage import export


def _export(issues):
    out = io.StringIO()
    export.write_csv(issues, out)
    return list(csv.DictReader(io.StringIO(out.getvalue())))


def test_columns_are_unchanged():
    out = io.StringIO()
    export.write_csv([], out)
    assert out.getvalue().strip() == "id,title,type,priority,component,author,created"


def test_priority_uses_p_scale_from_rules():
    rows = _export([make_issue(7, "App crashes on start")])
    assert rows[0]["priority"] == "P2"


def test_saved_named_severity_is_written_as_p_scale():
    labels = {"type": "bug", "severity": "critical", "component": "sync"}
    rows = _export([make_issue(8, "Lost notes", labels=labels)])
    assert rows[0]["priority"] == "P1"
    assert rows[0]["component"] == "sync"
