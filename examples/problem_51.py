# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_51_nonexistent_dst_times.csv", dtype="string")
parsed = pd.to_datetime(df["local_time"], format="%Y-%m-%d %H:%M:%S")

# SOLUTION
localized = parsed.dt.tz_localize("Europe/Bucharest", nonexistent="NaT")
nonexistent = parsed.notna() & localized.isna()
adjusted = parsed.dt.tz_localize(
    "Europe/Bucharest", nonexistent="shift_forward"
)
df["dst_adjusted"] = nonexistent

# VERIFY
assert df.loc[nonexistent, "event_id"].tolist() == ["E002"]
assert df["dst_adjusted"].sum() == 1
assert adjusted.dt.strftime("%H:%M").tolist() == [
    "02:45", "04:00", "04:15"
]
assert adjusted.notna().all()
assert df["local_time"].iloc[1] == "2026-03-29 03:15:00"
