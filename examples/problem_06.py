# SYMPTOM
import pandas as pd
df = pd.read_csv(
    "problem_06_long_ids.csv", dtype={"account_id": "string"}
)
as_float = df["account_id"].astype("float64")
back_to_text = as_float.map(lambda value: f"{value:.0f}")

# SOLUTION
exact = df["account_id"].copy()
assert exact.str.fullmatch(r"[0-9]+").all()

# VERIFY
assert exact.tolist() == [
    "1234567890123456789", "7000000000000000001", "9007199254740993"
]
assert exact.ne(back_to_text).all()
assert back_to_text.iloc[0] == "1234567890123456768"
