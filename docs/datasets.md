# Dataset register (Track 3, Day 9)

| # | Dataset | Source / author | What it is | Used by | Licence | Verified |
|---|---|---|---|---|---|---|
| 1 | MetroPT-3 Air Compressor | UCI ML Repository, id 791; Davari N., Veloso B., Ribeiro R., Gama J. (2021), IEEE DSAA; DOI 10.24432/C5VW3R | 1,516,948 rows, 15 sensors, 10s sampling, Feb-Aug 2020, 4 air-leak failure intervals | RotGuard (Kuwait, Offshore) | CC BY 4.0 | Tavily/web: archive.ics.uci.edu/dataset/791; creators and licence confirmed |
| 2 | Hotel Booking Demand | Kaggle, Jesse Mostipak; original Antonio N., Almeida A., Nunes L., Data in Brief Vol 22, Feb 2019, DOI 10.1016/j.dib.2018.11.126 | 119,390 bookings, 32 columns, 2 hotels (Portugal), Jul 2015-Aug 2017 | DepositIQ (Bahrain, Hotel) | CC BY 4.0 | Tavily/web: kaggle.com/datasets/jessemostipak/hotel-booking-demand; licence CC BY 4.0 |
| 3 | The Met Open Access | The Metropolitan Museum of Art; collectionapi.metmuseum.org; GitHub metmuseum/openaccess | ~504,000 artwork records, 54 columns, CC0 metadata + public-domain images | LuxShot (Monaco, Yacht/Car-Yacht Dealing) | CC0 1.0 | Tavily/web: metmuseum.github.io; licence CC0 |

## Slices committed

- data/metropt_slice.csv: 46 rows (15 normal Feb 1 + 7/8/8/8 from failure windows F1-F4).
- data/hotel_slice.csv: 50 rows (stratified by deposit_type: 20/20/10).
- data/met_slice.csv: 35 rows (public-domain objects with primaryImage).
