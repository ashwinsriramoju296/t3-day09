import os
from luxshot.model import load_rows, assess_row, classify, similarity

DATA = os.path.join("data", "met_slice.csv")


def test_slice_loads():
    rows = load_rows(DATA)
    assert 20 <= len(rows) <= 60


def test_classify_returns_known():
    rows = load_rows(DATA)
    k = classify(rows[0])
    assert k in ("painting", "furniture", "costume", "ceramic", "default")


def test_assess_returns_plan():
    rows = load_rows(DATA)
    r = assess_row(rows[0], rows)
    assert r["decision"] == "ASSET_PLAN_READY"
    assert len(r["shot_list"]) >= 4
    assert isinstance(r["moodboard"], list)
    assert r["reasons"]


def test_moodboard_excludes_self():
    rows = load_rows(DATA)
    r = assess_row(rows[0], rows)
    ids = [m["objectID"] for m in r["moodboard"]]
    assert rows[0]["objectID"] not in ids


def test_similarity_self_higher_than_random():
    rows = load_rows(DATA)
    s_self = similarity(rows[0], rows[0])
    s_other = similarity(rows[0], rows[1])
    assert s_self >= s_other


def test_all_rows_assessable():
    rows = load_rows(DATA)
    for r in rows:
        res = assess_row(r, rows)
        assert res["decision"] == "ASSET_PLAN_READY"
        assert res["shot_list"]
