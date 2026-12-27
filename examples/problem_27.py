# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_27_regex_cleanup.csv", dtype="string")
digits_only = df["value_raw"].str.replace(r"\D", "", regex=True)
bad = pd.to_numeric(digits_only)

# SOLUTION
values = pd.to_numeric(df["value_raw"], errors="raise")

# VERIFY
assert bad.tolist() == [125, 32, 80, 75]
assert values.tolist() == [12.5, -3.2, 8.0, 0.75]
assert df["value_raw"].tolist() == ["+12.5", "-3.2", "8.0", "0.75"]
assert bad.iloc[3] / values.iloc[3] == 100
