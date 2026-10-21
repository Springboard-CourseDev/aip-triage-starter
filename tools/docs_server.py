"""Read-only MCP server for the team's docs/ and tickets/ folders.

Runs over stdio. Start it by hand with:

    uv run python tools/docs_server.py

It offers four tools: search_docs, read_doc, list_tickets and read_ticket.
It only reads Markdown files inside docs/ and tickets/ and refuses any path
that leads outside them. See docs/docs-server.md.
"""

from __future__ import annotations

from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
TICKETS_DIR = REPO_ROOT / "tickets"
MAX_RESULTS = 20

READ_ONLY = ToolAnnotations(read_only_hint=True, destructive_hint=False, open_world_hint=False)

server = MCPServer("pinejot-triage-docs")


class PathRefused(ToolError):
    """Raised when a requested path is outside the allowed folder or not Markdown."""


def resolve_inside(base: Path, relative: str) -> Path:
    """Return the Markdown file at `relative` inside `base`.

    Raises PathRefused for a path outside `base` or a file that is not
    Markdown, and ToolError if the file does not exist. The MCP client gets
    the message as a tool error.
    """
    if "\x00" in relative:
        raise PathRefused(f"refused: {relative!r} contains a null byte")
    base = base.resolve()
    target = (base / relative).resolve()
    if not target.is_relative_to(base):
        raise PathRefused(f"refused: {relative!r} is outside {base.name}/")
    if target.suffix != ".md":
        raise PathRefused(f"refused: {relative!r} is not a Markdown file")
    if not target.is_file():
        raise ToolError(f"no such file in {base.name}/: {relative}")
    return target


def _markdown_files(base: Path) -> list[Path]:
    """Markdown files under `base`, leaving out any symlink that leads outside it."""
    root = base.resolve()
    found = []
    for path in base.rglob("*.md"):
        target = path.resolve()
        if target.is_relative_to(root) and target.is_file():
            found.append(path)
    return sorted(found)


def search_files(base: Path, query: str) -> list[str]:
    """Return "path:line: text" for each line that contains every word in the query."""
    words = query.lower().split()
    if not words:
        return []
    results = []
    for path in _markdown_files(base):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if all(word in line.lower() for word in words):
                results.append(f"{path.relative_to(base).as_posix()}:{number}: {line.strip()}")
                if len(results) >= MAX_RESULTS:
                    return results
    return results


@server.tool(annotations=READ_ONLY)
def search_docs(query: str) -> list[str]:
    """Search the docs/ folder. Returns matching lines as "path:line: text"."""
    return search_files(DOCS_DIR, query)


@server.tool(annotations=READ_ONLY)
def read_doc(path: str) -> str:
    """Read one Markdown file from docs/, for example "export.md" or "decisions/0001-csv-export-keeps-p1-p4.md"."""
    return resolve_inside(DOCS_DIR, path).read_text(encoding="utf-8")


@server.tool(annotations=READ_ONLY)
def list_tickets() -> list[str]:
    """List the ticket files in tickets/ with each ticket's title line."""
    listing = []
    for path in _markdown_files(TICKETS_DIR):
        first = path.read_text(encoding="utf-8").splitlines()[:1]
        title = first[0].lstrip("# ").strip() if first else ""
        listing.append(f"{path.name}: {title}")
    return listing


@server.tool(annotations=READ_ONLY)
def read_ticket(name: str) -> str:
    """Read one ticket from tickets/, for example "TRI-17.md"."""
    return resolve_inside(TICKETS_DIR, name).read_text(encoding="utf-8")


if __name__ == "__main__":
    server.run("stdio")
