# llm: the model client

Code: `triage/llm.py`. The newest module. Checked with `mypy --strict`.

Every call to a language model goes through this module. The rules are in
[decision 0003](decisions/0003-model-client.md). In short:

- The API key comes from one environment variable, `GEMINI_API_KEY`,
  `ANTHROPIC_API_KEY` or `OPENAI_API_KEY`, never from a file.
- The model name comes from `TRIAGE_MODEL`.
- Tests use `FakeModelClient` and never call the network.

## What is here

- `ModelClient`: a `typing.Protocol` with one method,
  `complete(prompt: str) -> str`. It sends one prompt and returns the reply
  as plain text.
- `FakeModelClient(replies)`: returns the scripted replies in order and
  records every prompt in `.prompts`. A call past the last reply raises
  `AssertionError`, so a test catches an unexpected extra call.

## What is not here yet

There is no real client and no provider package in the dependencies. No
command calls a model yet.

A real client is a class in this module, written for one provider, with the
same `complete` method. Code that needs a model takes a `ModelClient`
argument, so tests can pass a `FakeModelClient` instead.

When a feature needs more than plain text from the model, extend the
interface here and update `FakeModelClient` to match, so tests can keep using
it.

## Testing code that uses a model

```python
from triage.llm import FakeModelClient

client = FakeModelClient(["bug"])
# pass client to the code under test, then check client.prompts
```
