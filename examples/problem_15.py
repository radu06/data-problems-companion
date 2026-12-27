# SYMPTOM
import pandas as pd
import numpy as np
df = pd.read_csv("problem_15_missing_vs_zero.csv")
filled_mean = df["reading"].fillna(0).mean()

# SOLUTION
missing_mask = df["reading"].isna()
real_zero_mask = df["reading"].eq(0)
observed_mean = df["reading"].mean()

# VERIFY
assert missing_mask.sum() == 2 and real_zero_mask.sum() == 1
assert np.isclose(filled_mean, 2.0)
assert np.isclose(observed_mean, 10 / 3)
assert df["reading"].notna().sum() == 3
