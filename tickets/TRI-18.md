# TRI-18: Suggest an issue type with a language model

- Status: open
- Reported by: Priya Halvorsen
- Created: 2026-10-23

## What we need

The keyword rules get the type wrong on about 4 in 10 recently closed
issues. Bug reports written as questions are the most common miss. We want
to try a language model on this, starting small: one call that suggests a
type for one issue, so we can see the answers next to the rules.

## Acceptance criteria

- [ ] `triage suggest <id>` prints a suggested type for one issue: `bug`,
      `feature request` or `question`.
- [ ] The model call follows decision 0003: it goes through
      `triage/llm.py`, the key comes from the provider's environment
      variable, and the model name comes from `TRIAGE_MODEL`.
- [ ] With no key set, the command prints a clear message and exits with a
      non-zero code. No traceback.
- [ ] At least one test, using `FakeModelClient`. The tests pass with no key
      and no network.
- [ ] The provider's package is added with `uv add`, and the `uv.lock`
      change is part of the pull request.
- [ ] `make check` passes.

## Notes

Labels for severity and component come later. This ticket is the type only.
