# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_46_dates.csv", dtype="string")
month_first = pd.to_datetime(df["date_raw"], format="%m/%d/%Y")

# SOLUTION
parsed = pd.to_datetime(
    df["date_raw"], format="%d/%m/%Y", errors="raise"
)
df["date"] = parsed

# VERIFY
assert month_first.ne(parsed).all()
assert parsed.dt.strftime("%Y-%m-%d").tolist() == [
    "2026-02-01", "2026-03-05", "2026-04-11", "2026-06-12"
]
assert df["date_raw"].iloc[0] == "01/02/2026"
