.PHONY: setup test typecheck check

setup:
	uv sync --locked

test:
	uv run pytest

typecheck:
	uv run mypy

check: test typecheck
