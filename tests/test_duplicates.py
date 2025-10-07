from conftest import make_issue

from triage import duplicates


def test_same_title_is_a_duplicate():
    issue = make_issue(1, "Export to HTML loses images")
    other = make_issue(2, "Export to HTML loses images")
    found = duplicates.find_duplicates(issue, [other])
    assert [(o["id"], s) for o, s in found] == [(2, 1.0)]


def test_unrelated_titles_are_not_duplicates():
    issue = make_issue(1, "Export to HTML loses images")
    other = make_issue(2, "Dark mode please")
    assert duplicates.find_duplicates(issue, [other]) == []


def test_issue_is_not_its_own_duplicate():
    issue = make_issue(1, "Search is slow")
    assert duplicates.find_duplicates(issue, [issue]) == []
