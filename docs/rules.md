# rules: keyword labeling

Code: `triage/rules.py`. One of the older modules.

`label(issue)` takes an issue dictionary and returns:

```python
{"type": "bug", "severity": "P2", "component": "sync", "matched": ["crash", "sync"]}
```

How each label is chosen, from the lowercased title and body:

- Type: a title ending in `?` means question. Otherwise the first match in
  `QUESTION_WORDS`, then `FEATURE_WORDS`, then `BUG_WORDS` wins. With no
  match the type is `bug`.
- Severity: questions and feature requests are always `P4`. For bugs,
  `P1_WORDS` gives `P1`, then `P2_WORDS` gives `P2`, otherwise `P3`.
- Component: the first component in `COMPONENT_WORDS` with a matching word.
  With no match the component is `editor`.

`matched` lists the words that decided each label, which helps when a label
looks wrong.

## How good is it

On the 20 recently closed issues, the rules agree with the final type label
on 12 (60%). Run `triage label <id>` on a closed issue to see the rules'
answer next to the final labels. Common misses: bug reports written as
questions, feature requests that use bug words like "doesn't", and short
messages with no keywords.

The keyword lists match substrings, so "tag" also matches "stage". Keep that
in mind when adding words.
