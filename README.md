# Malaysia Cost of Living Pipeline

A data pipeline that collects Malaysian fuel price data, cleans it and
stores it in PostgreSQL for analysis.

**Status:** In progress. Data loads into PostgreSQL, automation next.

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

You need Python and [Docker](https://docs.docker.com/get-docker/) installed, with Docker running.

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env

docker run --name costdb -e POSTGRES_PASSWORD=your_password_here -e POSTGRES_DB=costdb -p 5433:5432 -v costdata:/var/lib/postgresql/data -d postgres:16

# Wait a few seconds for PostgreSQL to start before the next step
Get-Content schema.sql | docker exec -i costdb psql -U postgres -d costdb
python load.py
```

To reproduce the findings above, run `python explore.py` (no database needed).

## Roadmap

- [x] Explore the data
- [x] Load into PostgreSQL
- [ ] Automate with Airflow
- [ ] Build a dashboard