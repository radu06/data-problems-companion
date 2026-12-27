# SYMPTOM
import pandas as pd
df = pd.read_csv(
    "problem_03_normalization_collision.csv", dtype="string"
)
assert df["customer_key"].is_unique

# SOLUTION
df["key_norm"] = df["customer_key"].str.strip().str.upper()
collisions = df.loc[
    df["key_norm"].duplicated(keep=False)
].sort_values("key_norm")

# VERIFY
assert df["customer_key"].is_unique
assert not df["key_norm"].is_unique
assert collisions["key_norm"].value_counts().to_dict() == {
    "AC-101": 2, "BC-202": 2
}
assert df.loc[1, "customer_key"] == " ac-101 "
