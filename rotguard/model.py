"""RotGuard: early-warning for offshore/industrial compressor failure.

Uses the MetroPT-3 Air Compressor dataset (UCI) sensor readings.
"""
from __future__ import annotations

import csv
import json
import math
import os
import statistics
from dataclasses import dataclass, asdict
from typing import List, Dict, Any

SENSORS = ["TP2", "TP3", "H1", "DV_pressure", "Reservoirs",
           "Oil_temperature", "Motor_current"]

DEFAULT_DATA = os.path.join("data", "metropt_slice.csv")

FAILURE_WINDOWS = [
    ("F1", "2020-04-18 00:00:00", "2020-04-18 23:59:59"),
    ("F2", "2020-05-29 23:30:00", "2020-05-30 06:00:00"),
    ("F3", "2020-06-05 10:00:00", "2020-06-07 14:30:00"),
    ("F4", "2020-07-15 14:30:00", "2020-07-15 19:00:00"),
]


def parse_ts(s: str):
    try:
        return s.strip()
    except Exception:
        return s


def load_rows(path: str) -> List[Dict[str, str]]:
    with open(path, newline="") as fh:
        reader = csv.DictReader(fh)
        return [r for r in reader]


def baseline_stats(rows: List[Dict[str, str]], n: int = 15):
    base = rows[:n]
    stats = {}
    for s in SENSORS:
        vals = [float(r[s]) for r in base]
        m = statistics.fmean(vals)
        sd = statistics.pstdev(vals)
        if sd == 0 or math.isnan(sd):
            sd = 1e-9
        stats[s] = (m, sd)
    return stats


def z_score(value: float, mean: float, sd: float) -> float:
    return (value - mean) / sd


def assess_row(row: Dict[str, str], stats: Dict[str, tuple]) -> Dict[str, Any]:
    reasons: List[str] = []
    zs = {}
    for s in SENSORS:
        v = float(row[s])
        m, sd = stats[s]
        z = z_score(v, m, sd)
        zs[s] = z
        if abs(z) >= 2.5:
            reasons.append(
                f"{s} deviated: {v:.4g} vs baseline {m:.4g} (z={z:.2f})"
            )
    max_abs = max((abs(z) for z in zs.values()), default=0.0)
    if max_abs >= 3.0:
        decision = "CRITICAL"
    elif max_abs >= 2.5:
        decision = "WARNING"
    else:
        decision = "OK"
    return {
        "timestamp": row.get("timestamp", ""),
        "decision": decision,
        "max_abs_z": round(max_abs, 4),
        "reasons": reasons,
        "z_scores": {k: round(v, 4) for k, v in zs.items()},
    }


def failure_label(ts: str) -> str:
    for name, start, end in FAILURE_WINDOWS:
        if start <= ts <= end:
            return name
    return "normal"


def main(argv=None):
    import argparse
    p = argparse.ArgumentParser(description="RotGuard compressor early warning")
    p.add_argument("--data", default=DEFAULT_DATA, help="path to CSV slice")
    p.add_argument("--index", type=int, default=0, help="row index in slice")
    p.add_argument("--json", action="store_true", help="emit JSON")
    args = p.parse_args(argv)

    rows = load_rows(args.data)
    if not rows:
        raise SystemExit("no rows loaded")
    if args.index < 0 or args.index >= len(rows):
        raise SystemExit(f"index out of range (0..{len(rows)-1})")
    stats = baseline_stats(rows)
    result = assess_row(rows[args.index], stats)
    result["row_index"] = args.index
    result["failure_window"] = failure_label(result["timestamp"])
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"RotGuard decision: {result['decision']}")
        print(f"  row_index: {result['row_index']}")
        print(f"  timestamp: {result['timestamp']}")
        print(f"  failure_window: {result['failure_window']}")
        print(f"  max_abs_z: {result['max_abs_z']}")
        if result["reasons"]:
            print("  reasons:")
            for r in result["reasons"]:
                print(f"    - {r}")
        else:
            print("  reasons: none")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
