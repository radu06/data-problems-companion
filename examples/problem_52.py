# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_52_dst_hours.csv")
utc = pd.to_datetime(df["timestamp_utc"], utc=True)
local = utc.dt.tz_convert("America/New_York")

# SOLUTION
start = pd.Timestamp("2026-03-08", tz="America/New_York")
end = pd.Timestamp("2026-03-09", tz="America/New_York")
expected = pd.date_range(start, end, freq="h", inclusive="left")
expected_utc = expected.tz_convert("UTC")

# VERIFY
assert len(expected) == len(utc) == 23
assert pd.DatetimeIndex(utc).equals(expected_utc)
assert local.dt.hour.tolist() == [0, 1] + list(range(3, 24))
assert utc.diff().dropna().eq(pd.Timedelta(hours=1)).all()
