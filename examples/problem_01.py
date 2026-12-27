# SYMPTOM
import pandas as pd
left = pd.read_csv("problem_01_left.csv")
right = pd.read_csv("problem_01_right.csv")
comparison = left.merge(right, on="record_id")

# SOLUTION
cols = ["record_id", "amount", "status"]
left_norm = left.sort_values(cols).reset_index(drop=True)
right_norm = right.sort_values(cols).reset_index(drop=True)

# VERIFY
assert len(left) == len(right) == 4
assert len(comparison) == 6
assert not left["record_id"].is_unique
assert not right["record_id"].is_unique
pd.testing.assert_frame_equal(left_norm, right_norm)
