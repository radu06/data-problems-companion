# SYMPTOM
import pandas as pd
try:
    pd.read_csv("problem_38_broken.csv")
except pd.errors.ParserError:
    pass
else:
    raise AssertionError("Malformed CSV unexpectedly parsed")
skipped = pd.read_csv("problem_38_broken.csv", on_bad_lines="skip")

# SOLUTION
df = pd.read_csv("problem_38_correct.csv")

# VERIFY
assert len(skipped) == 1 and len(df) == 2
assert df.columns.tolist() == ["customer_id", "name", "address"]
assert df["customer_id"].tolist() == [1001, 1002]
assert df["customer_id"].is_unique
assert df["address"].tolist() == [
    "Bucharest, Sector 1", "Cluj-Napoca, Romania"
]
