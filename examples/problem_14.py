# SYMPTOM
import pandas as pd
import numpy as np
df = pd.read_csv("problem_14_sentinel_values.csv")
raw_mean = df["temperature"].mean()

# SOLUTION
sentinel = df["temperature"].eq(-9999)
temperature = df["temperature"].mask(sentinel)

# VERIFY
assert raw_mean < -1000
assert sentinel.sum() == temperature.isna().sum() == 2
assert temperature.eq(0).sum() == 1
assert np.isclose(temperature.mean(), (21.5 + 19.8 + 0.0) / 3)
assert df["temperature"].eq(-9999).sum() == 2
