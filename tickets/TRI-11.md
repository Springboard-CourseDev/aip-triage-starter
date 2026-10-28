# TRI-11: Setup check should say which API key variables are set

- Status: done (2026-10-28)
- Reported by: Tomasz Brennan
- Created: 2026-10-26

## What we need

With decision 0003, keys come from environment variables. When a key is
missing, people find out from an error deep in a provider's package. The
setup check should say up front which key variables are set.

## Acceptance criteria

- [x] `triage doctor` lists `GEMINI_API_KEY`, `ANTHROPIC_API_KEY` and
      `OPENAI_API_KEY` as set or not set.
- [x] It never prints a key's value, not even part of it.
- [x] A missing key does not fail the check, since nothing needs one yet.
- [x] It also shows `TRIAGE_MODEL`.
