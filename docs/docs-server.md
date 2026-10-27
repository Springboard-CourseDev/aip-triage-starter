# docs-server: read-only docs for coding tools

Code: `tools/docs_server.py`. A small MCP server, built on the official MCP
Python SDK, that lets a coding tool search and read this repo's `docs/` and
`tickets/` folders. It talks over stdio.

## Tools

| Tool | Argument | Returns |
|---|---|---|
| `search_docs` | `query` | Lines in `docs/` that contain every word of the query, as `path:line: text`. At most 20. |
| `read_doc` | `path`, relative to `docs/` | The file's text |
| `list_tickets` | none | One line per ticket: file name and title |
| `read_ticket` | `name`, such as `TRI-17.md` | The ticket's text |

All four are marked read-only. The server can only read Markdown files
inside `docs/` and `tickets/`. A path that leads anywhere else, such as
`../data/open_issues.json`, `../.env` or `/etc/passwd`, is refused with an
error.

## Start it by hand

```bash
uv run python tools/docs_server.py
```

or `make docs-server`. It then waits for MCP messages on standard input, so
the terminal looks idle. Press Ctrl+C to stop it. Normally a coding tool
starts the server itself from its MCP configuration. This repo does not
include that configuration.

## Tests

`tests/test_docs_server.py` covers search, reading a doc and a ticket, the
refusal of paths outside the two folders, and a call through an MCP client
connected in the same process.
