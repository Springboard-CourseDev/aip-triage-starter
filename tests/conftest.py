import json
import shutil
from pathlib import Path

import pytest

from triage import store

REPO_DATA = Path(__file__).resolve().parent.parent / "data"


@pytest.fixture
def data_copy(tmp_path, monkeypatch):
    """Point triage.store at a copy of data/ so a test can write to it."""
    folder = tmp_path / "data"
    shutil.copytree(REPO_DATA, folder)
    monkeypatch.setattr(store, "DATA_DIR", str(folder))
    return folder


def make_issue(issue_id=1, title="Something", body="", **extra):
    issue = {
        "id": issue_id,
        "title": title,
        "body": body,
        "author": "tester",
        "created": "2026-01-01",
        "closed": None,
        "state": "open",
        "labels": None,
        "resolution": None,
    }
    issue.update(extra)
    return issue


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))
