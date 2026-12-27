# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_04_entities.csv", dtype="string")
whole_row_duplicates = df.duplicated().sum()

# SOLUTION
repeated = df["customer_id"].duplicated(keep=False)
review = df.loc[repeated].sort_values("customer_id")
uncontested = df.loc[~repeated].copy()

# VERIFY
assert whole_row_duplicates == 0
assert review["customer_id"].tolist() == [
    "C001", "C001", "C002", "C002"
]
assert uncontested["customer_id"].tolist() == ["C003"]
assert len(review) + len(uncontested) == len(df)
assert uncontested["customer_id"].is_unique
