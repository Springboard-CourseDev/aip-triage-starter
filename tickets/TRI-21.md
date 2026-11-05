# TRI-21: Separate paths for bugs, feature requests and questions

- Status: open
- Reported by: Odile Varga
- Created: 2026-11-02

## What we need

Bugs, feature requests and questions need different things. A bug needs a
severity and a component and maybe a duplicate check. A question mostly
needs a reply. One prompt that does everything is getting long. We want to
try two designs and pick one based on numbers.

## Acceptance criteria

- [ ] Design A: one model call decides the type, and the code then sends the
      issue to a separate handler for bugs, feature requests and questions.
- [ ] Design B: the bug handler is rebuilt so the model works in a loop and
      decides which of two tools to call, stopping after at most four turns.
- [ ] Both designs run on the same labeled issues with the TRI-19 script.
      Accuracy, token counts and elapsed time are compared in a table.
- [ ] A short decision record in `docs/decisions/` says which design we
      keep and why.
- [ ] Tests use `FakeModelClient`. `make check` passes.
