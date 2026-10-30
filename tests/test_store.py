from triage import store


def test_all_three_files_load():
    assert len(store.load("archive")) > 0
    assert len(store.load("recent")) > 0
    assert len(store.load("open")) > 0


def test_ids_are_unique_across_files():
    ids = [issue["id"] for issue in store.load_all()]
    assert len(ids) == len(set(ids))


def test_find_returns_none_for_unknown_id():
    assert store.find(999999) is None


def test_save_open_round_trip(data_copy):
    issues = store.load("open")
    issues[0]["title"] = "Changed"
    store.save_open(issues)
    assert store.load("open")[0]["title"] == "Changed"
