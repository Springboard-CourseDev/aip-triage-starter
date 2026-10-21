import asyncio
import shutil
from pathlib import Path

import pytest
from mcp import Client
from mcp.server.mcpserver.exceptions import ToolError

from tools import docs_server
from tools.docs_server import PathRefused


def test_search_finds_lines_in_docs() -> None:
    results = docs_server.search_docs("csv export")
    assert results
    assert any(r.startswith("decisions/0001-csv-export-keeps-p1-p4.md:") for r in results)


def test_search_with_no_words_returns_nothing() -> None:
    assert docs_server.search_docs("   ") == []


def test_read_doc() -> None:
    text = docs_server.read_doc("decisions/0001-csv-export-keeps-p1-p4.md")
    assert "P1 to P4" in text


def test_list_and_read_tickets() -> None:
    listing = docs_server.list_tickets()
    assert any(line.startswith("TRI-17.md:") for line in listing)
    assert "duplicates" in docs_server.read_ticket("TRI-17.md")


@pytest.mark.parametrize(
    "path",
    [
        "../README.md",
        "../data/open_issues.json",
        "../tickets/TRI-17.md",
        "/etc/passwd",
        "decisions/../../pyproject.toml",
        "export.md\x00.txt",
        "../README.md\x00",
    ],
)
def test_read_doc_refuses_paths_outside_docs(path: str) -> None:
    with pytest.raises(PathRefused):
        docs_server.read_doc(path)


def test_read_ticket_refuses_paths_outside_tickets() -> None:
    with pytest.raises(PathRefused):
        docs_server.read_ticket("../docs/export.md")


@pytest.fixture
def outside_links(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Copies of docs/ and tickets/ that each hold a symlink to a file outside them."""
    outside = tmp_path / "outside.md"
    outside.write_text("# TRI-99: outside-marker text\n", encoding="utf-8")
    docs = tmp_path / "docs"
    tickets = tmp_path / "tickets"
    shutil.copytree(docs_server.DOCS_DIR, docs)
    shutil.copytree(docs_server.TICKETS_DIR, tickets)
    (docs / "leak.md").symlink_to(outside)
    (tickets / "TRI-99.md").symlink_to(outside)
    monkeypatch.setattr(docs_server, "DOCS_DIR", docs)
    monkeypatch.setattr(docs_server, "TICKETS_DIR", tickets)


@pytest.mark.usefixtures("outside_links")
def test_outside_symlinks_are_left_out_and_refused() -> None:
    assert docs_server.search_docs("outside-marker") == []
    assert not any(line.startswith("TRI-99.md") for line in docs_server.list_tickets())
    with pytest.raises(PathRefused):
        docs_server.read_doc("leak.md")
    with pytest.raises(PathRefused):
        docs_server.read_ticket("TRI-99.md")
    assert docs_server.search_docs("csv export")


def test_missing_file_is_an_error() -> None:
    with pytest.raises(ToolError, match="no such file"):
        docs_server.read_doc("no-such-page.md")


def test_tools_over_mcp() -> None:
    async def call() -> tuple[set[str], bool, bool, str]:
        async with Client(docs_server.server) as client:
            tools = {tool.name for tool in (await client.list_tools()).tools}
            good = await client.call_tool("read_doc", {"path": "export.md"})
            bad = await client.call_tool("read_doc", {"path": "../pyproject.toml"})
            return tools, good.is_error, bad.is_error, str(bad.content)

    tools, good_failed, bad_failed, bad_text = asyncio.run(call())
    assert tools == {"search_docs", "read_doc", "list_tickets", "read_ticket"}
    assert not good_failed
    assert bad_failed
    assert "refused" in bad_text
