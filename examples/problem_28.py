# SYMPTOM
import pandas as pd
df = pd.read_csv(
    "problem_28_replace_scope.csv",
    dtype="string", keep_default_na=False,
)
bad = df["code"].str.replace("NA", "", regex=False)

# SOLUTION
df["code_clean"] = df["code"].replace({"NA": pd.NA, "NONE": pd.NA})

# VERIFY
assert bad.tolist() == ["", "TO", "CADA", "NONE", "BA"]
assert df["code_clean"].isna().sum() == 2
assert df.loc[[1, 2, 4], "code_clean"].tolist() == [
    "NATO", "CANADA", "BANANA"
]
assert df["code"].iloc[0] == "NA"
