# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_34_stale_formulas.csv")

# SOLUTION
recomputed = df["input_a"] + df["input_b"]
stale = df.loc[recomputed.ne(df["cached_result"])].copy()

# VERIFY
assert recomputed.tolist() == [15, 23]
assert df["cached_result"].tolist() == [12, 23]
assert stale["id"].tolist() == [1]
assert df["formula"].tolist() == ["=B2+C2", "=B3+C3"]
