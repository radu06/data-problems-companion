# SYMPTOM
import pandas as pd
import numpy as np
df = pd.read_csv("problem_25_integer_overflow.csv")
narrow = df["transactions"].astype("int16").to_numpy()
overflowed = np.add(narrow[0], narrow[1], dtype=np.int16)

# SOLUTION
counts = df["transactions"].astype("int64")
total = counts.sum()

# VERIFY
assert narrow.tolist() == [30000, 30000, 10000]
assert int(overflowed) == -5536
assert int(counts.iloc[0] + counts.iloc[1]) == 60000
assert total == 70000
