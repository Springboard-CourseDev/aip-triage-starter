# duplicates: the duplicate finder

Code: `triage/duplicates.py`. One of the older modules.

`find_duplicates(issue, candidates, threshold=0.5)` compares the issue's
title with each candidate's title and returns `(candidate, score)` pairs at
or above the threshold, best first. The issue itself is skipped.

The score is the share of title words the two titles have in common: the
number of shared words divided by the number of distinct words in both
titles together. Identical titles score 1.0. Titles with no words in common
score 0.

Only titles are compared. Two reports of the same problem in different words
will not match, which is a known limit.

## Which issues are candidates

`triage duplicates <id>` passes the archive and the open issues. It never
passes the recently closed issues, because those must stay out of any
search (see [data.md](data.md)). A test in `tests/test_cli.py` checks this.

## Changing the threshold

`THRESHOLD` is 0.5. Lower values find more matches and more false ones. Run
`triage duplicates` on a few open issues before and after a change.
