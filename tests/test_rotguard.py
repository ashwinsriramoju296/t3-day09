import os
import pytest
from rotguard.model import load_rows, baseline_stats, assess_row, failure_label

DATA = os.path.join("data", "metropt_slice.csv")


def test_slice_loads():
    rows = load_rows(DATA)
    assert len(rows) >= 20
    assert len(rows) <= 60


from rotguard.model import SENSORS

def test_baseline_finite():
    rows = load_rows(DATA)
    stats = baseline_stats(rows)
    assert set(stats.keys()) == set(SENSORS)
    for m, sd in stats.values():
        assert m == m and sd > 0


def test_normal_row_ok():
    rows = load_rows(DATA)
    stats = baseline_stats(rows)
    r = assess_row(rows[0], stats)
    assert r["decision"] == "OK"


def test_failure_row_flagged():
    rows = load_rows(DATA)
    stats = baseline_stats(rows)
    r = assess_row(rows[22], stats)
    assert r["decision"] in ("WARNING", "CRITICAL")
    assert r["reasons"]


def test_failure_label():
    assert failure_label("2020-05-29 23:30:08") == "F2"
    assert failure_label("2020-02-01 00:00:00") == "normal"


def test_all_failure_rows_have_reasons():
    rows = load_rows(DATA)
    stats = baseline_stats(rows)
    failure_rows = [r for r in rows if failure_label(r["timestamp"]) != "normal"]
    assert len(failure_rows) >= 4
    for r in failure_rows:
        res = assess_row(r, stats)
        assert res["reasons"], res
