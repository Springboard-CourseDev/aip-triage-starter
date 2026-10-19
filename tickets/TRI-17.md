# TRI-17: triage duplicates misses an obvious duplicate

- Status: open
- Reported by: Priya Halvorsen
- Created: 2026-10-19

## What happened

#246 came in last week. It is the same problem as #58 from last year, and
the two titles read the same. `triage duplicates 246` says:

```
No likely duplicates found for #246.
```

I expected #58 at the top of the list. I think I have seen the same thing
with #251 and #41.

## Acceptance criteria

- [ ] `triage duplicates 246` lists #58.
- [ ] `triage duplicates 251` lists #41.
- [ ] A test fails before the fix and passes after it.
- [ ] Duplicates that are found today are still found, for example
      `triage duplicates 244` still lists #84.
