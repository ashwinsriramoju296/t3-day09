# PRD: RotGuard (Kuwait)

## Problem
Offshore and industrial rotating equipment (air compressors, APUs) fail without warning, causing downtime and safety risk. Operators need early warning from existing sensor telemetry before a failure escalates.

## Buyer
Offshore and industrial operators in Kuwait (oil/gas and marine services). Buyer: maintenance manager / reliability engineer at offshore platforms and industrial plants.

## Industry (locked)
- Primary: 3 Offshore
- Fusion: 42 Hardware / IoT / VLSI / Chip Design, 46 Observability / Security

## Country
Kuwait. Pricing in KWD.

## Dataset
- MetroPT-3 Air Compressor dataset, UCI Machine Learning Repository (id 791).
- Authors: Davari N., Veloso B., Ribeiro R., Gama J. (2021), INESC TEC / University of Porto.
- DOI: 10.24432/C5VW3R. Licence: CC BY 4.0.
- URL: https://archive.ics.uci.edu/dataset/791/metropt+3+dataset
- Slice: data/metropt_slice.csv (46 rows).

## AI feature
Unsupervised anomaly detection: baseline mean/std from first 15 normal rows (Feb 1 2020), z-score per sensor, max |z| threshold. Decision OK / WARNING / CRITICAL with per-sensor reasons. Failure windows F1-F4 from the maintenance report are used only for evaluation, not training.

## Pricing (KWD)
- Starter: KWD 49/month (single compressor, email alerts)
- Pro: KWD 149/month (up to 10 units, dashboard, API)
- Enterprise: KWD 499/month (unlimited units, on-prem, SLA)

## GTM
Direct outreach to Kuwait offshore operators and maintenance contractors; pilot on one platform; case study; channel partners (industrial IoT resellers).

## Moat
Domain-tuned thresholds on real compressor telemetry; failure-interval evaluation; explainable per-sensor reasons; integration with existing SCADA.

## Negative result (honest)
Baseline std is tiny because the first 15 rows are near-identical (2 minutes of stable operation). This inflates z-scores and can produce false positives on normal rows (e.g., row 2 flagged CRITICAL due to motor current z=3.74). A production version must use a longer baseline (first month) and robust thresholds. Group rates on the 46-row slice are unstable.
