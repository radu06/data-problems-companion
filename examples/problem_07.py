# SYMPTOM
import pandas as pd
default = pd.read_csv("problem_07_identifiers.csv")

# SOLUTION
df = pd.read_csv(
    "problem_07_identifiers.csv", dtype={"customer_id": "string"}
)
valid_format = df["customer_id"].str.fullmatch(r"[0-9]{6}", na=False)

# VERIFY
assert default["customer_id"].tolist() == [1234, 4518, 27]
assert df["customer_id"].tolist() == ["001234", "004518", "000027"]
assert valid_format.all()
assert df["customer_id"].is_unique
