# SYMPTOM
import pandas as pd
sales = pd.read_csv("problem_24_sales.csv")
source_total = sales["sales"].sum()
default = sales.groupby("region")["sales"].sum()

# SOLUTION
regional = sales.groupby("region", dropna=False)["sales"].sum()
missing_region = sales.loc[sales["region"].isna()]

# VERIFY
assert source_total == 2100 and default.sum() == 1300
assert regional.sum() == source_total
assert len(missing_region) == 2
assert missing_region["sales"].sum() == 800
assert regional.loc["North"] == 500
assert regional.loc["South"] == 800
