# SYMPTOM
import pandas as pd
customers = pd.read_csv("problem_08_customers.csv")
broken = pd.read_csv("problem_08_regions_broken.csv")
expanded = customers.merge(broken, on="region_code", how="left")

# SOLUTION
try:
    customers.merge(
        broken, on="region_code", how="left", validate="many_to_one"
    )
except pd.errors.MergeError:
    pass
else:
    raise AssertionError("Conflicting lookup was accepted")
regions = pd.read_csv("problem_08_regions_correct.csv")
result = customers.merge(
    regions, on="region_code", how="left",
    validate="many_to_one", indicator=True,
)

# VERIFY
assert len(expanded) == 8
assert regions["region_code"].is_unique
assert len(result) == len(customers) == 6
assert result["_merge"].eq("both").all()
assert result["customer_id"].tolist() == (
    customers["customer_id"].tolist()
)
