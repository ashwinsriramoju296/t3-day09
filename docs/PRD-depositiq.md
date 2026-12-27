# PRD: DepositIQ (Bahrain)

## Problem
Hotels lose revenue to cancellations and no-shows. Revenue desks need a decision on deposit policy per booking (No Deposit / Refundable / Non Refund) to balance conversion and protection.

## Buyer
Hotel revenue managers and front-office managers in Bahrain (city and resort hotels). Buyer: revenue manager at a 4-5 star hotel.

## Industry (locked)
- Primary: 13 Hotel
- Fusion: 54 Growth / Revenue Analytics, 51 B2B Micro-SaaS

## Country
Bahrain. Pricing in BHD.

## Dataset
- Hotel Booking Demand (Antonio, Almeida, Nunes, Data in Brief Vol 22, Feb 2019).
- Kaggle copy: https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- Original paper DOI: 10.1016/j.dib.2018.11.126. Licence: CC BY 4.0.
- Slice: data/hotel_slice.csv (50 rows, stratified by deposit_type).

## AI feature
Risk scoring from booking attributes (lead time, deposit type, previous cancellations, customer type, market segment, ADR). Decision ALLOW_NO_DEPOSIT / REQUIRE_REFUNDABLE_DEPOSIT / REQUIRE_NON_REFUND with reasons citing observed cancellation rates by group and lead-time bucket from the slice.

## Pricing (BHD)
- Starter: BHD 19/month (single property, up to 500 bookings/month)
- Pro: BHD 49/month (up to 5 properties, API, reports)
- Enterprise: BHD 149/month (chain, SSO, SLA)

## GTM
Direct sales to Bahrain hotels; free 30-day trial; partnerships with PMS vendors; content on revenue-management forums.

## Moat
Cancellation-rate priors from a real public dataset; explainable per-booking reasons; lightweight, no PMS replacement.

## Negative result (honest)
The slice is small (50 rows). Group cancellation rates are unstable: in this slice, "Non Refund" bookings show 100% cancellation (20/20) and "Refundable" only 162 rows exist in the full data. These rates should not be quoted as population rates. Production use needs the full 119,390 rows and a validated model.
