# SYMPTOM
import pandas as pd
crm = pd.read_csv("problem_02_crm.csv", dtype="string")
billing = pd.read_csv("problem_02_billing.csv", dtype="string")
combined = pd.concat([crm, billing], ignore_index=True)

# SOLUTION
key = ["source", "customer_id"]
assert combined[key].notna().all().all()
conflicts = combined.loc[
    combined["customer_id"].duplicated(keep=False)
]

# VERIFY
assert crm["customer_id"].is_unique
assert billing["customer_id"].is_unique
assert not combined["customer_id"].is_unique
assert not combined.duplicated(key).any()
assert conflicts["name"].tolist() == ["Alice", "Alicia"]
assert len(combined) == 5
