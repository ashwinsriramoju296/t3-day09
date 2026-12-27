import os
import pytest
from depositiq.model import load_rows, assess_row, lead_bucket

DATA = os.path.join("data", "hotel_slice.csv")


def test_slice_loads():
    rows = load_rows(DATA)
    assert 20 <= len(rows) <= 60


def test_lead_bucket():
    assert lead_bucket(10) == "0-30"
    assert lead_bucket(60) == "31-90"
    assert lead_bucket(120) == "91-180"
    assert lead_bucket(300) == "181+"


def test_assess_returns_decision():
    rows = load_rows(DATA)
    r = assess_row(rows[0], rows)
    assert r["decision"] in ("REQUIRE_NON_REFUND", "REQUIRE_REFUNDABLE_DEPOSIT", "ALLOW_NO_DEPOSIT")
    assert 0 <= r["risk_score"] <= 100
    assert r["reasons"]


def test_no_deposit_high_risk_long_lead():
    rows = load_rows(DATA)
    row = dict(rows[0])
    row["deposit_type"] = "No Deposit"
    row["lead_time"] = "250"
    row["previous_cancellations"] = "2"
    row["customer_type"] = "Transient"
    row["market_segment"] = "Online TA"
    r = assess_row(row, rows)
    assert r["decision"] == "REQUIRE_NON_REFUND"
    assert r["risk_score"] >= 60


def test_refundable_or_no_deposit_low_risk():
    rows = load_rows(DATA)
    row = dict(rows[0])
    row["deposit_type"] = "Non Refund"
    row["lead_time"] = "5"
    row["previous_cancellations"] = "0"
    row["customer_type"] = "Contract"
    row["market_segment"] = "Direct"
    r = assess_row(row, rows)
    assert r["decision"] in ("ALLOW_NO_DEPOSIT", "REQUIRE_REFUNDABLE_DEPOSIT")
    assert r["risk_score"] < 60


def test_all_rows_assessable():
    rows = load_rows(DATA)
    for r in rows:
        res = assess_row(r, rows)
        assert res["decision"] in ("REQUIRE_NON_REFUND", "REQUIRE_REFUNDABLE_DEPOSIT", "ALLOW_NO_DEPOSIT")
