"""DepositIQ: hotel deposit and cancellation-policy decision product.

Uses the Hotel Booking Demand dataset (Antonio, Almeida, Nunes, 2019).
"""
from __future__ import annotations

import csv
import json
import math
import os
from dataclasses import dataclass
from typing import List, Dict, Any

DEFAULT_DATA = os.path.join("data", "hotel_slice.csv")

HIGH_LEAD_DAYS = 180
RISKY_SEGMENTS = {"Online TA", "Offline TA/TO", "Groups"}


def _num(v, default=0.0):
    try:
        if v is None or v == "" or str(v).lower() == "na" or str(v).lower() == "null":
            return default
        return float(v)
    except (ValueError, TypeError):
        return default


def load_rows(path: str) -> List[Dict[str, str]]:
    with open(path, newline="") as fh:
        return [r for r in csv.DictReader(fh)]


def cancellation_rate(rows: List[Dict[str, str]], **filters) -> float:
    sel = rows
    for k, v in filters.items():
        sel = [r for r in sel if r.get(k) == v]
    if not sel:
        return 0.0
    canc = sum(1 for r in sel if str(r.get("is_canceled", "")).strip() == "1")
    return canc / len(sel)


def lead_bucket(lead_time: float) -> str:
    if lead_time <= 30:
        return "0-30"
    if lead_time <= 90:
        return "31-90"
    if lead_time <= 180:
        return "91-180"
    return "181+"


def assess_row(row: Dict[str, str], rows: List[Dict[str, str]]) -> Dict[str, Any]:
    lead_time = _num(row.get("lead_time"))
    deposit_type = row.get("deposit_type", "")
    customer_type = row.get("customer_type", "")
    market_segment = row.get("market_segment", "")
    prev_canc = _num(row.get("previous_cancellations"))
    adr = _num(row.get("adr"))

    reasons: List[str] = []
    risk = 0

    group_rows = [r for r in rows if r.get("deposit_type") == deposit_type]
    group_rate = (sum(1 for r in group_rows if str(r.get("is_canceled")) == "1")
                  / len(group_rows)) if group_rows else 0.0
    reasons.append(
        f"deposit_type={deposit_type!r}: observed cancellation rate "
        f"{group_rate:.1%} over {len(group_rows)} bookings in slice"
    )

    if lead_time > HIGH_LEAD_DAYS:
        risk += 25
        reasons.append(f"lead_time {lead_time:.0f} days > {HIGH_LEAD_DAYS}: late cancellation risk")
    lb = lead_bucket(lead_time)
    lb_rows = [r for r in rows if lead_bucket(_num(r.get("lead_time"))) == lb]
    lb_rate = (sum(1 for r in lb_rows if str(r.get("is_canceled")) == "1")
               / len(lb_rows)) if lb_rows else 0.0
    reasons.append(f"lead_time bucket {lb}: observed cancellation rate {lb_rate:.1%}")

    if deposit_type == "No Deposit":
        risk += 25
        reasons.append("no deposit currently: guest has no skin in the game")
    if prev_canc > 0:
        risk += 20
        reasons.append(f"previous_cancellations={prev_canc:.0f}: repeat cancellation history")
    if customer_type == "Transient":
        risk += 10
        reasons.append("customer_type=Transient: higher no-show/cancel tendency")
    if market_segment in RISKY_SEGMENTS:
        risk += 10
        reasons.append(f"market_segment={market_segment!r}: higher cancellation tendency")
    if adr and adr > 150:
        risk += 5
        reasons.append(f"adr={adr:.0f}: high-value booking, protect revenue")

    risk = min(100, risk)

    if risk >= 60:
        decision = "REQUIRE_NON_REFUND"
        recommended_deposit = "Non Refund"
    elif risk >= 35:
        decision = "REQUIRE_REFUNDABLE_DEPOSIT"
        recommended_deposit = "Refundable"
    else:
        decision = "ALLOW_NO_DEPOSIT"
        recommended_deposit = "No Deposit"

    return {
        "decision": decision,
        "risk_score": risk,
        "recommended_deposit": recommended_deposit,
        "lead_bucket": lb,
        "group_cancellation_rate": round(group_rate, 4),
        "lead_bucket_cancellation_rate": round(lb_rate, 4),
        "reasons": reasons,
    }


def main(argv=None):
    import argparse
    p = argparse.ArgumentParser(description="DepositIQ deposit/cancellation policy")
    p.add_argument("--data", default=DEFAULT_DATA)
    p.add_argument("--index", type=int, default=0)
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)

    rows = load_rows(args.data)
    if not rows:
        raise SystemExit("no rows loaded")
    if args.index < 0 or args.index >= len(rows):
        raise SystemExit(f"index out of range (0..{len(rows)-1})")
    result = assess_row(rows[args.index], rows)
    result["row_index"] = args.index
    result["lead_time"] = rows[args.index].get("lead_time")
    result["deposit_type"] = rows[args.index].get("deposit_type")
    result["is_canceled"] = rows[args.index].get("is_canceled")
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"DepositIQ decision: {result['decision']}")
        print(f"  row_index: {result['row_index']}")
        print(f"  lead_time: {result['lead_time']}")
        print(f"  current deposit_type: {result['deposit_type']}")
        print(f"  is_canceled (actual): {result['is_canceled']}")
        print(f"  risk_score: {result['risk_score']}")
        print(f"  recommended_deposit: {result['recommended_deposit']}")
        print(f"  group_cancellation_rate: {result['group_cancellation_rate']}")
        print("  reasons:")
        for r in result["reasons"]:
            print(f"    - {r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
