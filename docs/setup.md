# Setup, dependencies and the lockfile

## Commands

| Task | Make | Without make |
|---|---|---|
| Set up | `make setup` | `uv sync --locked` |
| Run tests | `make test` | `uv run pytest` |
| Type check | `make typecheck` | `uv run mypy` |
| Both checks | `make check` | |
| Start the docs server | `make docs-server` | `uv run python tools/docs_server.py` |

Run `uv run triage doctor` after setup to check the result.

## uv and the lockfile

Dependencies are managed with [uv](https://docs.astral.sh/uv/). They are
declared in `pyproject.toml` and pinned, with hashes, in `uv.lock`. Commit
both files together.

The build backend pin in `pyproject.toml` (`uv_build==0.11.25`) must move
together with the uv version in `.github/workflows/ci.yml`, so both always
name the same uv release.

`uv sync --locked` installs exactly what `uv.lock` lists and stops with an
error if the lockfile is out of date with `pyproject.toml`. Setup and CI both
use it, so nobody installs a version that was not reviewed in a lockfile
change.

The project depends on the MCP Python SDK (for the docs server), plus pytest
and mypy for development. There is no model provider package yet.

## The 7-day release-age wait

`pyproject.toml` sets:

```toml
[tool.uv]
exclude-newer = "7 days"
```

uv's settings reference
(<https://docs.astral.sh/uv/reference/settings/#exclude-newer>) describes
`exclude-newer` in these words:

> Limit candidate packages to those that were uploaded prior to the given
> date.

> Accepts RFC 3339 timestamps (e.g., `2006-12-02T02:07:43Z`), a "friendly"
> duration (e.g., `24 hours`, `1 week`, `30 days`), or an ISO 8601 duration
> (e.g., `PT24H`, `P7D`, `P30D`).

The uv resolution guide
(<https://docs.astral.sh/uv/concepts/resolution/#dependency-cooldowns>) calls
a duration a dependency cooldown:

> uv also supports dependency "cooldowns" in which resolution will ignore
> packages newer than a duration.

What this means in practice:

- When uv resolves dependencies (`uv lock`, `uv add`, `uv lock --upgrade`), it
  ignores any package file uploaded in the last 7 days. That gives other
  users time to find a malicious or broken release before this project
  installs it.
- The cutoff uses the upload time of each file, not the release date of the
  version.
- `uv.lock` records the wait under `[options]` as `exclude-newer-span = "P7D"`.
  The guide says uv "will not update the lockfile when the current time
  changes" and recalculates the cutoff "when a new resolution is performed,
  e.g., when `--upgrade` or `--refresh` is used."
- To exempt one package, or give it a longer wait, use
  `exclude-newer-package` in the same table. The settings reference has the
  format.

## Adding or updating a dependency

1. `uv add <package>` (or `uv add --dev <package>` for a tool only used in
   development). uv picks the newest version that is at least 7 days old and
   updates `pyproject.toml` and `uv.lock`.
2. Read the `uv.lock` diff. Check the package name is spelled right and see
   which other packages came with it.
3. Run `make check`.
4. Commit `pyproject.toml` and `uv.lock` together.
