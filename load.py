import os

import pandas as pd
import psycopg
from dotenv import load_dotenv

load_dotenv()

# 1. Extract
URL = "https://storage.data.gov.my/commodities/fuelprice.csv"
df = pd.read_csv(URL)
print("Downloaded", len(df), "rows")

expected = [
    "series_type", "date", "ron95", "ron97", "diesel", "diesel_eastmsia",
    "ron95_budi95", "ron95_skps", "diesel_skds", "diesel_budi",
]

if list(df.columns) != expected:
    raise ValueError(f"Columns changed: {list(df.columns)}")

if len(df) < 987:
    raise ValueError(f"Too few rows: {len(df)}")

# 2. Transform
df = df.astype(object).where(df.notna(), None)
rows = df.values.tolist()

# 3. Load
sql = """
INSERT INTO fuel_price (
    series_type, date, ron95, ron97, diesel, diesel_eastmsia,
    ron95_budi95, ron95_skps, diesel_skds, diesel_budi
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (series_type, date) DO UPDATE SET
    ron95 = EXCLUDED.ron95,
    ron97 = EXCLUDED.ron97,
    diesel = EXCLUDED.diesel,
    diesel_eastmsia = EXCLUDED.diesel_eastmsia,
    ron95_budi95 = EXCLUDED.ron95_budi95,
    ron95_skps = EXCLUDED.ron95_skps,
    diesel_skds = EXCLUDED.diesel_skds,
    diesel_budi = EXCLUDED.diesel_budi
"""

with psycopg.connect(
    host=os.environ["DB_HOST"],
    port=os.environ["DB_PORT"],
    dbname=os.environ["DB_NAME"],
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
) as conn:
    with conn.cursor() as cur:
        cur.executemany(sql, rows)

print("Loaded", len(rows), "rows")