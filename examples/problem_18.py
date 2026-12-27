# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_18_boolean_text.csv", dtype="string")
truthy = df["active_raw"].astype(bool)

# SOLUTION
mapping = {"true": True, "false": False, "1": True, "0": False}
normalized = df["active_raw"].str.lower()
df["active"] = normalized.map(mapping).astype("boolean")
unexpected = df.loc[df["active"].isna(), ["record_id", "active_raw"]]

# VERIFY
assert truthy.all()
assert unexpected.empty
assert df["active"].tolist() == [True, False, True, False, True, False]
assert pd.Series(["maybe"]).map(mapping).isna().all()
assert df["active_raw"].iloc[1] == "False"
