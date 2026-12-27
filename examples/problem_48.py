# SYMPTOM
import pandas as pd
df = pd.read_csv(
    "problem_48_date_boundary.csv", parse_dates=["event_time"]
)
bad = df.loc[df["event_time"].between("2026-01-01", "2026-01-31")]

# SOLUTION
start = pd.Timestamp("2026-01-01")
end = pd.Timestamp("2026-02-01")
january = df.loc[(df["event_time"] >= start) & (df["event_time"] < end)]

# VERIFY
assert bad["event_id"].tolist() == ["E001", "E002"]
assert january["event_id"].tolist() == ["E001", "E002", "E003"]
boundary = pd.Series([start, end - pd.Timedelta(1, "ns"), end])
assert ((boundary >= start) & (boundary < end)).tolist() == [
    True, True, False
]
