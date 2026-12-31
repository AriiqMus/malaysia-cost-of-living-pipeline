import pandas as pd

# Load the fuel price data
df = pd.read_csv("data/fuelprice.csv")

# Check the data
print(df.head())
print(df["series_type"].value_counts())
print(df["date"].min(), "to", df["date"].max())
print(df.isna().sum())
print("Duplicates:", df.duplicated(["series_type", "date"]).sum())

# Keep only actual prices
prices = df[df["series_type"] == "level"]

# First average is wrong because it includes weekly changes
print("Wrong average:", df["ron95"].mean())
print("Correct average:", prices["ron95"].mean())

# Keep only weekly price changes
changes = df[df["series_type"] == "change_weekly"]
print(changes.head())
print(changes["ron95"].max())

# Show the top 3 biggest RON95 increases
top = changes.sort_values("ron95", ascending=False)
print(top[["date", "ron95"]].round(2).head(3))
