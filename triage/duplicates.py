"""Find issues that look like duplicates of a given issue.

Compares titles and bodies word by word and scores the overlap from 0 to 1. Callers
pass in the candidates.
"""

THRESHOLD = 0.5


def title_words(title):
    return set(title.split())


def similarity(title_a, title_b):
    a = title_words(title_a)
    b = title_words(title_b)
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def find_duplicates(issue, candidates, threshold=THRESHOLD):
    """Return (candidate, score) pairs at or above the threshold, best first."""
    found = []
    for other in candidates:
        if other["id"] == issue["id"]:
            continue
        score = similarity(
            issue["title"] + " " + issue["body"], other["title"] + " " + other["body"]
        )
        if score >= threshold:
            found.append((other, score))
    found.sort(key=lambda pair: pair[1], reverse=True)
    return found
