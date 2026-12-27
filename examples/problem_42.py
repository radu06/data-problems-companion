# SYMPTOM
import pandas as pd
df = pd.read_csv(
    "problem_42_late_arrivals.csv",
    parse_dates=["event_time", "ingested_at"],
)

# SOLUTION
day = df["event_time"].between(
    "2026-09-30", "2026-10-01", inclusive="left"
)
first_cutoff = pd.Timestamp("2026-10-02")
later_cutoff = pd.Timestamp("2026-10-04")
provisional = df.loc[day & (df["ingested_at"] < first_cutoff)]
revised = df.loc[day & (df["ingested_at"] < later_cutoff)]
late = revised.loc[revised["ingested_at"] >= first_cutoff]

# VERIFY
assert provisional["transaction_id"].tolist() == ["T001", "T002"]
assert revised["transaction_id"].tolist() == [
    "T001", "T002", "T003", "T004"
]
assert late["transaction_id"].tolist() == ["T003", "T004"]
assert len(revised) - len(provisional) == len(late) == 2
