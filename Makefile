.PHONY: setup test typecheck check docs-server

setup:
	uv sync --locked

test:
	uv run pytest

typecheck:
	uv run mypy

check: test typecheck

docs-server:
	uv run python tools/docs_server.py
