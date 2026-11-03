import pytest

from triage.llm import FakeModelClient, ModelClient


def test_returns_replies_in_order() -> None:
    client = FakeModelClient(["bug", "question"])
    assert client.complete("first") == "bug"
    assert client.complete("second") == "question"


def test_records_prompts() -> None:
    client = FakeModelClient(["ok"])
    client.complete("Label this issue: sync is broken")
    assert client.prompts == ["Label this issue: sync is broken"]


def test_extra_call_fails_loudly() -> None:
    client = FakeModelClient(["only one"])
    client.complete("one")
    with pytest.raises(AssertionError, match="call 2"):
        client.complete("two")


def test_fake_matches_the_interface() -> None:
    # mypy checks this file (see pyproject.toml), so this assignment fails
    # `make typecheck` if FakeModelClient stops matching ModelClient.
    client: ModelClient = FakeModelClient(["ok"])
    assert client.complete("hi") == "ok"
