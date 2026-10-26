# 0003: One module for model calls

- Date: 2026-10-26
- Status: accepted
- Decided by: Odile Varga, Tomasz Brennan, Priya Halvorsen

## Context

We plan to add features that call a language model, starting with
suggesting a type for a new issue (TRI-18). Each of us has an account with a
different provider, and we may switch providers later. We want to keep API
keys out of the repo and out of logs, and we do not want the test suite to
need a key, a network connection or a paid account.

## Decision

1. Every model call goes through one small module, `triage/llm.py`. No other
   module imports a provider's package or calls a provider's API.
2. The provider's API key is read only from an environment variable:
   `GEMINI_API_KEY`, `ANTHROPIC_API_KEY` or `OPENAI_API_KEY`. It is never
   read from a file, including `.env`, and never written to a file or a log.
   In a codespace, set it as a Codespaces secret.
3. The model name comes from the `TRIAGE_MODEL` environment variable, not
   from code.
4. Code that needs a model takes a client as an argument. Tests pass
   `FakeModelClient`, which returns scripted replies and records the prompts
   it was given. Tests never call the network.
5. The client interface starts as one plain-text call:
   `complete(prompt) -> str`. It grows in `triage/llm.py` when a feature
   needs more, and `FakeModelClient` grows with it.

## Consequences

- `triage/llm.py` has the interface and the fake client, with tests. The
  first feature that needs a model adds the real client for one provider
  and adds that provider's package with `uv add`, under the release-age
  wait (see `docs/setup.md`).
- A provider change touches one module.
- Anyone reviewing a change can search for the provider's package name and
  expect to find it only in `triage/llm.py`.
- `triage doctor` reports which key variables are set, without printing
  them.
