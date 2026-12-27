# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_53_timezone_date.csv")
utc = pd.to_datetime(df["event_time_utc"], utc=True)

# SOLUTION
local = utc.dt.tz_convert("America/New_York")
df["business_date"] = local.dt.date

# VERIFY
assert utc.iloc[0].strftime("%Y-%m-%d") == "2026-06-01"
assert df["business_date"].astype(str).tolist() == [
    "2026-05-31", "2026-06-01", "2026-06-01"
]
pd.testing.assert_series_equal(local.dt.tz_convert("UTC"), utc)
