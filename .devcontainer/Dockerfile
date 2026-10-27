FROM mcr.microsoft.com/devcontainers/python:3.12-bookworm

# uv, pinned, installed the way uv's Docker guide shows:
# https://docs.astral.sh/uv/guides/integration/docker/
COPY --from=ghcr.io/astral-sh/uv:0.11.25 /uv /uvx /bin/
