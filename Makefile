.PHONY: setup test typecheck check docs-server

setup:
	uv sync --locked
	@if [ ! -f .env ]; then cp .env.example .env && echo "Copied .env.example to .env"; fi

test:
	uv run pytest

typecheck:
	uv run mypy

check: test typecheck

docs-server:
	uv run python tools/docs_server.py
