# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_50_naive_time.csv")
ts = pd.to_datetime(df["timestamp"], format="%Y-%m-%d %H:%M:%S")

# SOLUTION
local = ts.dt.tz_localize("Europe/Bucharest")
utc = local.dt.tz_convert("UTC")

# VERIFY
assert ts.dt.tz is None
assert utc.dt.strftime("%Y-%m-%d %H:%M").tolist() == [
    "2026-03-01 08:00", "2026-03-01 10:00", "2026-03-01 12:00"
]
pd.testing.assert_series_equal(local.dt.tz_localize(None), ts)
