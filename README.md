# t3-day09: Track 3 AI-First Product Manager, Day 9

Three product proofs for Ashwin Sriramoju. Aimed at buyers in Kuwait, Bahrain, Monaco and the EU.

## Products

1. RotGuard (Kuwait) - early warning for offshore/industrial compressor and rotating-equipment failure. CLI: `python -m rotguard.cli --index 0`
2. DepositIQ (Bahrain) - deposit and cancellation-policy decision for hotel revenue desks. CLI: `python -m depositiq.cli --index 0`
3. LuxShot (Monaco) - creative-asset planner for luxury brokers (shot list + moodboard). CLI: `python -m luxshot.cli --index 0`

## Setup

```bash
pip install -r requirements.txt
python -m pytest -q
```

## Data

Real slices in `data/`:
- data/metropt_slice.csv (46 rows, MetroPT-3, CC BY 4.0)
- data/hotel_slice.csv (50 rows, Hotel Booking Demand, CC BY 4.0)
- data/met_slice.csv (35 rows, The Met Open Access, CC0)

## Docs

- docs/datasets.md
- docs/PRD-rotguard.md, docs/PRD-depositiq.md, docs/PRD-luxshot.md
- docs/pricing-gtm.md
