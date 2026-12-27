# SYMPTOM
import pandas as pd
jan = pd.read_csv("problem_29_january.csv")
feb = pd.read_csv("problem_29_february.csv")
raw = pd.concat([jan, feb], ignore_index=True)

# SOLUTION
expected = ["order_id", "quantity", "unit_price"]
assert jan.columns.tolist() == expected
assert feb.columns.tolist() != expected
feb = feb.rename(columns={"unitprice": "unit_price"})
for frame in [jan, feb]:
    if frame.columns.tolist() != expected:
        raise ValueError("Unexpected input schema")
combined = pd.concat([jan, feb], ignore_index=True)

# VERIFY
assert {"unit_price", "unitprice"}.issubset(raw.columns)
assert combined.columns.tolist() == expected
assert combined["unit_price"].notna().all()
assert combined["order_id"].is_unique
assert len(combined) == 6
assert (combined["quantity"] * combined["unit_price"]).sum() == 135
