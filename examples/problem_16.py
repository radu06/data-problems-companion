# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_16_dropna_scope.csv")
all_complete = df.dropna()

# SOLUTION
required_fields = ["customer_id", "email"]
required = df.dropna(subset=required_fields)
excluded = df.loc[df[required_fields].isna().any(axis=1)]

# VERIFY
assert len(df) == 5 and len(all_complete) == 2
assert required["customer_id"].tolist() == [
    "C001", "C002", "C004", "C005"
]
assert excluded["customer_id"].tolist() == ["C003"]
assert len(required) + len(excluded) == len(df)
