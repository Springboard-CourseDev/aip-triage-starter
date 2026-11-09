import csv
import io

from conftest import read_json

from triage import store
from triage.cli import main


def run(capsys, *args):
    code = main(list(args))
    out = capsys.readouterr()
    return code, out.out, out.err


def test_list_open(capsys):
    code, out, _ = run(capsys, "list")
    assert code == 0
    assert len(out.splitlines()) == len(store.load("open"))


def test_show_closed_issue(capsys):
    code, out, _ = run(capsys, "show", "14")
    assert code == 0
    assert "critical (P1)" in out
    assert "Resolution:" in out


def test_unknown_id(capsys):
    code, _, err = run(capsys, "show", "999999")
    assert code == 1
    assert "No issue with id 999999" in err


def test_label_prints_rule_result(capsys):
    code, out, _ = run(capsys, "label", "265")
    assert code == 0
    assert "Type:      bug" in out
    assert "Severity:  high" in out


def test_label_apply_saves_to_open_file(capsys, data_copy):
    code, out, _ = run(capsys, "label", "265", "--apply")
    assert code == 0
    saved = {i["id"]: i for i in read_json(data_copy / "open_issues.json")}
    assert saved[265]["labels"] == {"type": "bug", "severity": "high", "component": "editor"}


def test_label_apply_refuses_closed_issue(capsys, data_copy):
    before = (data_copy / "archive_issues.json").read_text(encoding="utf-8")
    code, _, err = run(capsys, "label", "14", "--apply")
    assert code == 1
    assert "Only open issues" in err
    assert (data_copy / "archive_issues.json").read_text(encoding="utf-8") == before


def test_duplicates_finds_archive_issue(capsys):
    code, out, _ = run(capsys, "duplicates", "244")
    assert code == 0
    assert "#84" in out


def test_duplicates_never_lists_recent_issues(capsys):
    recent_ids = {i["id"] for i in store.load("recent")}
    for issue in store.load("open"):
        _, out, _ = run(capsys, "duplicates", str(issue["id"]))
        for issue_id in recent_ids:
            assert f"#{issue_id} " not in out


def test_report(capsys):
    code, out, _ = run(capsys, "report")
    assert code == 0
    assert out.startswith(f"Open issues: {len(store.load('open'))}")


def test_export_to_stdout(capsys):
    code, out, _ = run(capsys, "export")
    assert code == 0
    rows = list(csv.DictReader(io.StringIO(out)))
    assert len(rows) == len(store.load("open"))
    assert {row["priority"] for row in rows} <= {"critical", "high", "medium", "low"}


def test_export_to_file(capsys, tmp_path):
    target = tmp_path / "open.csv"
    code, out, _ = run(capsys, "export", "--output", str(target))
    assert code == 0
    assert target.read_text(encoding="utf-8").startswith("id,title,type,priority")
