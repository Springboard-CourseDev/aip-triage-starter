from conftest import make_issue

from triage import rules


def test_crash_is_a_bug():
    result = rules.label(make_issue(title="App crashes when I open a note"))
    assert result["type"] == "bug"
    assert result["severity"] == "high"


def test_question_mark_in_title():
    result = rules.label(make_issue(title="Where do attachments go?"))
    assert result["type"] == "question"
    assert result["severity"] == "low"


def test_feature_request():
    result = rules.label(make_issue(title="Please add a word count"))
    assert result["type"] == "feature request"


def test_matched_word_listed_once():
    result = rules.label(make_issue(title="Widget crashes on start"))
    assert result["matched"].count("crash") == 1


def test_component_from_keywords():
    result = rules.label(make_issue(title="Sync is slow", body="Takes ages on my laptop"))
    assert result["component"] == "sync"
