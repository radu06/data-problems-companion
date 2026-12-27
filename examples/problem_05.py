# SYMPTOM
import pandas as pd
customers = pd.read_csv("problem_05_customers.csv")
orders = pd.read_csv(
    "problem_05_orders.csv", dtype={"customer_id": "string"}
)
unmatched_text = orders.merge(
    customers.assign(
        customer_id=customers["customer_id"].astype("string")
    ),
    on="customer_id",
)

# SOLUTION
raw = customers["customer_id"].astype("string")
assert raw.str.fullmatch(r"[0-9]{1,3}").all()
customers["customer_id"] = raw.str.zfill(3)
assert orders["customer_id"].str.fullmatch(r"[0-9]{3}").all()
result = orders.merge(
    customers, on="customer_id", how="left", validate="many_to_one"
)

# VERIFY
assert unmatched_text.empty
assert result["customer_id"].tolist() == ["001", "002", "003", "004"]
assert result["segment"].tolist() == ["A", "B", "A", "C"]
assert len(result) == len(orders) == 4
