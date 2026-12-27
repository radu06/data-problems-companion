# SYMPTOM
import pandas as pd
df = pd.read_csv(
    "problem_41_excel_serial_dates.csv",
    dtype="string", keep_default_na=False,
)

# SOLUTION
has_value = df["raw_date"].ne("")
serial = pd.to_numeric(df.loc[has_value, "raw_date"], errors="raise")
df["event_date"] = pd.NaT
df.loc[has_value, "event_date"] = pd.to_datetime(
    serial, unit="D", origin="1899-12-30"
)

# VERIFY
valid = df["event_date"].dropna()
assert valid.dt.strftime("%Y-%m-%d").tolist() == [
    "2026-01-01", "2026-01-02", "2026-01-03"
]
assert df["event_date"].isna().sum() == 1
assert df["raw_date"].iloc[0] == "46023"
