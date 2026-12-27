# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_47_mixed_date_formats.csv", dtype="string")

# SOLUTION
raw = df["event_date"]
iso = raw.str.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", na=False)
dmy = raw.str.fullmatch(r"[0-9]{2}/[0-9]{2}/[0-9]{4}", na=False)
if not (iso | dmy).all():
    raise ValueError("Unexpected or missing date representation")
parsed = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")
parsed.loc[iso] = pd.to_datetime(
    raw.loc[iso], format="%Y-%m-%d", errors="raise"
)
parsed.loc[dmy] = pd.to_datetime(
    raw.loc[dmy], format="%d/%m/%Y", errors="raise"
)

# VERIFY
assert iso.sum() == 3 and dmy.sum() == 2
assert parsed.notna().all()
assert parsed.dt.strftime("%Y-%m-%d").tolist() == [
    "2026-01-15", "2026-02-03", "2026-03-18", "2026-04-27", "2026-06-05"
]
