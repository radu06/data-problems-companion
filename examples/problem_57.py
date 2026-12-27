# SYMPTOM
import pandas as pd
if int(pd.__version__.split(".")[0]) < 3:
    pd.options.mode.copy_on_write = True
df = pd.read_csv("problem_57_cow_update.csv")
mask = df["status"].eq("inactive")
inactive = df.loc[mask]
inactive["score"] = 0
parent_before_fix = df["score"].tolist()

# SOLUTION
df.loc[mask, "score"] = 0

# VERIFY
assert parent_before_fix == [10, 20, 30, 40]
assert inactive["score"].tolist() == [0, 0]
assert df["score"].tolist() == [10, 0, 30, 0]
assert df.loc[~mask, "score"].tolist() == [10, 30]
