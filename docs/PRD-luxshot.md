# PRD: LuxShot (Monaco)

## Problem
Luxury brokers (yachts, cars) need creative assets (shot lists, moodboards) for each listing but lack in-house creative teams. Producing a consistent, on-brand asset plan per listing is slow.

## Buyer
Luxury yacht and car brokers in Monaco. Buyer: listing broker / marketing manager at a brokerage.

## Industry (locked)
- Primary: 11 Yacht / Car-Yacht Dealing
- Fusion: 20 Fashion, 48 GenAI

## Country
Monaco (EU-facing). Pricing in EUR.

## Dataset
- The Metropolitan Museum of Art Open Access collection metadata.
- URL: https://github.com/metmuseum/openaccess and https://collectionapi.metmuseum.org
- Licence: CC0 1.0 (metadata and public-domain images).
- Slice: data/met_slice.csv (35 public-domain objects with primaryImage).

## AI feature
Classifies a listing reference into a shot-list template (painting/furniture/costume/ceramic/default) and builds a moodboard shortlist of Met objects by department/culture/medium similarity. Output: shot list + 5-reference moodboard + reasons.

## Pricing (EUR)
- Starter: EUR 79/month (up to 10 listings/month)
- Pro: EUR 199/month (unlimited listings, brand kit, export)
- Enterprise: EUR 499/month (agency, white-label, API)

## GTM
Direct outreach to Monaco brokerages; demo on a sample listing; partnerships with yacht shows; LinkedIn content.

## Moat
Real public image metadata; explainable similarity; brand-consistent templates; low cost per listing.

## Negative result (honest)
Classification is keyword-based on department/medium text, so 35 of 35 slice rows fall into "default" (mostly American Wing decorative arts). The shot-list templates are generic; a production version needs an image-based classifier and a richer reference set. Moodboard similarity is lexical and may return near-duplicates.
