import pandas as pd
import tidyspan

df = pd.read_csv("NYC.csv", nrows=10000)

pd.DataFrame({
    "start": (pd.to_datetime(df["pickup_datetime"]) - pd.Timestamp("1970-01-01")).dt.total_seconds(),
    "end": (pd.to_datetime(df["dropoff_datetime"]) - pd.Timestamp("1970-01-01")).dt.total_seconds(),
}).to_csv("nyc_numeric.csv", index=False)

out_df = tidyspan.from_csv("nyc_numeric.csv", start_col="start", end_col="end")

assert list(out_df.columns) >= ["start", "end", "span"]
assert (out_df["span"] == out_df["end"] - out_df["start"]).all()