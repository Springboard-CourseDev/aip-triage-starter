# TRI-22: See each step of a run, and approve before anything is posted

- Status: open
- Reported by: Priya Halvorsen
- Created: 2026-11-05

## What we need

When a label comes out wrong, we cannot tell which step went wrong. We also
want the app to propose labels and a reply to the user, and post nothing
until one of us says yes. We don't have access to the real issue tracker
from here yet, so posting is simulated for now.

## Acceptance criteria

- [ ] Each run records every step (each model call and each tool call) with
      its token counts and elapsed time, and a run can be looked at
      afterward for one issue.
- [ ] The app proposes labels and a short reply for an issue and shows them
      to a person.
- [ ] Nothing is posted unless the person approves. A rejected proposal is
      not posted.
- [ ] Posting is simulated: the app records what it would post. It makes no
      call to any outside system.
- [ ] Records of runs are written without asking for approval.
- [ ] Anything that changes a file in `data/` goes through a `triage`
      command (see `CONTRIBUTING.md`).
- [ ] Tests use `FakeModelClient`. `make check` passes.
