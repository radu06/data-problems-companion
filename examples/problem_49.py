# SYMPTOM
import pandas as pd
df = pd.read_csv(
    "problem_49_date_boundaries.csv", parse_dates=["event_time"]
)
target = pd.Timestamp("2026-06-30")
bad = df.loc[df["event_time"] <= target]

# SOLUTION
start = target
end = pd.Timestamp("2026-07-01")
result = df.loc[(df["event_time"] >= start) & (df["event_time"] < end)]

# VERIFY
assert bad["transaction_id"].tolist() == ["G001", "G002"]
assert result["transaction_id"].tolist() == ["G002", "G003", "G004"]
assert result["event_time"].dt.date.eq(target.date()).all()
