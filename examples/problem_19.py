# SYMPTOM
import pandas as pd
import numpy as np
df = pd.read_csv("problem_19_weighted_price.csv")
store_means = df.groupby("store")["price"].mean()
store_average = store_means.mean()

# SOLUTION
assert df[["price", "units"]].notna().all().all()
assert df["units"].ge(0).all()
assert df["units"].sum() > 0
weighted_price = (
    (df["price"] * df["units"]).sum() / df["units"].sum()
)

# VERIFY
assert np.isclose(store_average, 6.0)
assert df["units"].sum() == 50
assert np.isclose((df["price"] * df["units"]).sum(), 270)
assert np.isclose(weighted_price, 5.4)
