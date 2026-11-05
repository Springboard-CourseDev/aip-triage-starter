# TRI-19: Full labels from the model, and a way to measure them

- Status: open
- Reported by: Odile Varga
- Created: 2026-10-29

## What we need

Once TRI-18 works, the suggestion should cover all three labels: type,
severity and component. Before we rely on it, we need a number for how
often it is right, and a record of how many tokens each call uses and how
long it takes, so we can compare changes later.

## Acceptance criteria

- [ ] The suggestion returns type, severity and component in a fixed
      structure, not free text.
- [ ] Every value is checked against the allowed labels before the app uses
      it. A reply that is refused, cut off or has a value we don't allow is
      reported clearly and not used.
- [ ] A script runs the labeler on 10 to 20 of the recently closed issues
      and prints how many it gets right. It never uses archive issues for
      this (see `docs/data.md`).
- [ ] The model client in `triage/llm.py` makes no more than 15 model calls
      a minute, so the limit holds for every call, not only the script's.
      The script does no pacing of its own.
- [ ] If the script stops partway, running it again picks up where it left
      off instead of starting over.
- [ ] Every model call is logged with its token counts (prompt and reply)
      and the time it took. API keys never appear in the log.
- [ ] Tests use `FakeModelClient`. `make check` passes.
