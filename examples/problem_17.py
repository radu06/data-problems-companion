# SYMPTOM
import pandas as pd
df = pd.read_csv(
    "problem_17_amounts.csv", dtype="string", keep_default_na=False
)
converted = pd.to_numeric(df["amount_raw"], errors="coerce")

# SOLUTION
bad_values = df.loc[
    df["amount_raw"].ne("") & converted.isna(),
    ["transaction_id", "amount_raw"],
]
df["amount"] = converted

# VERIFY
assert bad_values["transaction_id"].tolist() == ["T003", "T005"]
assert bad_values["amount_raw"].tolist() == ["1O0.00", "12..50"]
assert len(df) == 6 and df["amount"].notna().sum() == 4
assert df["amount_raw"].ne("").all()
