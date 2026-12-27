# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_23_sales.csv")
try:
    df.pivot(index="store", columns="product", values="units")
except ValueError:
    pass
else:
    raise AssertionError("Duplicate-key pivot unexpectedly succeeded")

# SOLUTION
keys = ["store", "product"]
dupes = df.loc[df.duplicated(keys, keep=False)]
summary = df.groupby(keys, as_index=False)["units"].sum()
wide = summary.pivot(index="store", columns="product", values="units")

# VERIFY
assert len(dupes) == 4
assert not summary.duplicated(keys).any()
assert summary["units"].sum() == df["units"].sum() == 21
assert wide.loc["North", "P100"] == 7
assert wide.loc["South", "P200"] == 7
