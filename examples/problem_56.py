# SYMPTOM
import pandas as pd
jan = pd.read_csv("problem_56_january.csv", index_col=0)
feb = pd.read_csv("problem_56_february.csv", index_col=0)
preserved = pd.concat([jan, feb])

# SOLUTION
combined = pd.concat([jan, feb], ignore_index=True)

# VERIFY
assert not preserved.index.is_unique
assert len(preserved.loc[0]) == 2
assert combined.index.is_unique
assert combined["order_id"].is_unique
assert combined["order_id"].tolist() == [
    "A100", "A101", "A102", "B200", "B201", "B202"
]
assert combined["amount"].sum() == 210
