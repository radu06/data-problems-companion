# SYMPTOM
import pandas as pd
orders = pd.read_csv("problem_09_orders.csv")
customers = pd.read_csv("problem_09_customers.csv")
raw = orders.merge(
    customers, on="customer_id", how="left", indicator=True
)

# SOLUTION
known = orders.loc[orders["customer_id"].notna()]
unknown = orders.loc[orders["customer_id"].isna()].copy()
matched = known.merge(
    customers.loc[customers["customer_id"].notna()],
    on="customer_id", how="left", indicator=True,
    validate="many_to_one",
)

# VERIFY
assert raw.loc[raw["order_id"].eq("O002"), "_merge"].iloc[0] == "both"
assert unknown["order_id"].tolist() == ["O002"]
assert matched["customer_id"].notna().all()
assert matched["_merge"].eq("both").all()
assert len(matched) + len(unknown) == len(orders)
assert matched["amount"].sum() + unknown["amount"].sum() == 285
