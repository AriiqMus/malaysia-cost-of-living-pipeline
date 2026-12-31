# Malaysia Cost of Living Pipeline

A data pipeline that collects Malaysian fuel price data, cleans it and
stores it in PostgreSQL for analysis.

**Status:** In progress. Data exploration done, database next.

## Data source

[Price of Petroleum & Diesel](https://data.gov.my/data-catalogue/fuelprice)
from data.gov.my (CC BY 4.0), updated weekly.

## About the data

- 987 rows, from 2017-03-30 to 2026-12-31
- Each row is one date and one type:
  - `level`: price in RM per litre
  - `change_weekly`: change from the previous price
- `series_type` + `date` makes each row unique

## What I found

- Some subsidised price columns are blank because those prices did not exist
  yet (BUDI95 starts on 2025-09-30). I keep them as null, since 0 would mean
  the fuel was free.
- Prices and weekly changes share the same columns, so I filter to `level`
  before averaging. The RON95 average is RM2.21, but RM1.11 without the filter.
- The biggest weekly rise in unsubsidised RON95 was RM0.60 per litre. It
  happened twice, on 2026-03-12 and 2026-03-26.

## How to run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install pandas
python explore.py
```

## Roadmap

- [x] Explore the data
- [ ] Load into PostgreSQL
- [ ] Automate with Airflow
- [ ] Build a dashboard