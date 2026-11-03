"""The one module that talks to a language model.

Every model call in the application goes through this module. The rules are
in docs/decisions/0003-model-client.md:

- The provider's API key is read only from an environment variable
  (GEMINI_API_KEY, ANTHROPIC_API_KEY or OPENAI_API_KEY), never from a file.
- The model name comes from the TRIAGE_MODEL environment variable.
- Tests use FakeModelClient and never call the network.

No real client exists yet. A real client is a class with the same method as
ModelClient, written for one provider.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Protocol


class ModelClient(Protocol):
    """Something that sends a prompt to a model and returns the reply.

    This covers one plain-text call, which is all the application needs so
    far. When a feature needs more from the model, extend this interface in
    this module and update FakeModelClient to match.
    """

    def complete(self, prompt: str) -> str:
        """Send one prompt and return the model's reply as plain text."""
        ...


class FakeModelClient:
    """A ModelClient for tests.

    Returns the scripted replies in order, one per call, and records every
    prompt it was given in `prompts`. Raises AssertionError if called more
    times than there are replies, so a test notices unexpected extra calls.
    """

    def __init__(self, replies: Iterable[str]) -> None:
        self._replies = list(replies)
        self.prompts: list[str] = []

    def complete(self, prompt: str) -> str:
        self.prompts.append(prompt)
        if len(self.prompts) > len(self._replies):
            raise AssertionError(
                f"FakeModelClient got call {len(self.prompts)} "
                f"but only has {len(self._replies)} scripted replies"
            )
        return self._replies[len(self.prompts) - 1]
