"""LuxShot: luxury broker creative-asset product.

Turns a listing brief into a shot list and a moodboard shortlist
using The Met Open Access (CC0) collection metadata.
"""
from __future__ import annotations

import csv
import json
import os
from typing import List, Dict, Any

DEFAULT_DATA = os.path.join("data", "met_slice.csv")


def load_rows(path: str) -> List[Dict[str, str]]:
    with open(path, newline="") as fh:
        return [r for r in csv.DictReader(fh)]


SHOT_TEMPLATES = {
    "painting": [
        "Hero: full-frame artwork on neutral wall",
        "Detail: brushwork and surface texture macro",
        "Frame: moulding and hanging hardware",
        "Context: gallery or salon installation",
        "Palette: 5-colour swatch extracted from image",
    ],
    "furniture": [
        "Hero: three-quarter angle, soft daylight",
        "Detail: joinery and material close-up",
        "Macro: grain / patina / hardware",
        "Context: styled room setting",
        "Scale: object with a person for size reference",
    ],
    "costume": [
        "Hero: full garment on form or model",
        "Detail: textile weave and embroidery macro",
        "Drape: movement and silhouette study",
        "Accessory: pairing with jewellery or bag",
        "Palette: 5-colour swatch from fabric",
    ],
    "ceramic": [
        "Hero: clean studio shot on seamless",
        "Detail: glaze and surface texture",
        "Profile: side silhouette",
        "Context: styled tablescape",
        "Scale: in-hand or with prop",
    ],
    "default": [
        "Hero: clean studio shot on seamless",
        "Detail: material and finish close-up",
        "Macro: texture and patina",
        "Context: styled lifestyle scene",
        "Scale: object with reference object",
    ],
}


def classify(row: Dict[str, str]) -> str:
    text = " ".join([
        row.get("classification", ""),
        row.get("department", ""),
        row.get("medium", ""),
    ]).lower()
    if "paint" in text or "canvas" in text:
        return "painting"
    if "furniture" in text or "chair" in text or "table" in text or "andiron" in text:
        return "furniture"
    if "costume" in text or "dress" in text or "textile" in text or "silk" in text:
        return "costume"
    if "ceramic" in text or "porcelain" in text or "pottery" in text:
        return "ceramic"
    return "default"


def similarity(a: Dict[str, str], b: Dict[str, str]) -> int:
    score = 0
    if a.get("department") and a.get("department") == b.get("department"):
        score += 2
    if a.get("culture") and a.get("culture") == b.get("culture") and a.get("culture").strip():
        score += 2
    ma = set((a.get("medium") or "").lower().split())
    mb = set((b.get("medium") or "").lower().split())
    score += len(ma & mb)
    if a.get("classification") and a.get("classification") == b.get("classification") and a.get("classification").strip():
        score += 1
    return score


def moodboard(row: Dict[str, str], rows: List[Dict[str, str]], k: int = 5) -> List[Dict[str, Any]]:
    scored = []
    for other in rows:
        if other.get("objectID") == row.get("objectID"):
            continue
        s = similarity(row, other)
        if s > 0:
            scored.append((s, other))
    scored.sort(key=lambda x: (-x[0], x[1].get("objectID", "")))
    out = []
    for s, o in scored[:k]:
        out.append({
            "objectID": o.get("objectID"),
            "title": o.get("title"),
            "department": o.get("department"),
            "similarity": s,
            "image": o.get("primaryImage"),
        })
    return out


def assess_row(row: Dict[str, str], rows: List[Dict[str, str]]) -> Dict[str, Any]:
    kind = classify(row)
    shots = SHOT_TEMPLATES[kind]
    board = moodboard(row, rows, k=5)
    reasons = [
        f"classified listing as {kind!r} from department={row.get('department')!r}, medium={row.get('medium')!r}",
        f"generated {len(shots)} shot-list items",
        f"shortlisted {len(board)} moodboard references from Met Open Access",
    ]
    if board:
        reasons.append(f"top reference: {board[0]['title']} (similarity {board[0]['similarity']})")
    return {
        "decision": "ASSET_PLAN_READY",
        "objectID": row.get("objectID"),
        "title": row.get("title"),
        "kind": kind,
        "shot_list": shots,
        "moodboard": board,
        "reasons": reasons,
    }


def main(argv=None):
    import argparse
    p = argparse.ArgumentParser(description="LuxShot creative asset planner")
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
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"LuxShot decision: {result['decision']}")
        print(f"  row_index: {result['row_index']}")
        print(f"  objectID: {result['objectID']}")
        print(f"  title: {result['title']}")
        print(f"  kind: {result['kind']}")
        print("  shot_list:")
        for s in result["shot_list"]:
            print(f"    - {s}")
        print("  moodboard shortlist:")
        for m in result["moodboard"]:
            print(f"    - {m['objectID']} {m['title']} (sim={m['similarity']})")
        print("  reasons:")
        for r in result["reasons"]:
            print(f"    - {r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
