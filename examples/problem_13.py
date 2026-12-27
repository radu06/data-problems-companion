# SYMPTOM
import pandas as pd
default = pd.read_csv("problem_13_na_codes.csv")

# SOLUTION
df = pd.read_csv(
    "problem_13_na_codes.csv", keep_default_na=False, na_values=[""]
)
allowed = {"NA", "EU", "APAC"}
invalid = df.loc[
    df["market_code"].notna() & ~df["market_code"].isin(allowed)
]

# VERIFY
assert default["market_code"].isna().sum() == 3
assert df["market_code"].eq("NA").sum() == 2
assert df["market_code"].isna().sum() == 1
assert invalid.empty
missing = df.loc[df["market_code"].isna(), "customer_id"]
assert missing.tolist() == [1003]
