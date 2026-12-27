# SYMPTOM
import pandas as pd
orders = pd.read_csv("problem_10_orders.csv")
products = pd.read_csv("problem_10_products.csv")
inner = orders.merge(
    products, on="product_code", validate="many_to_one"
)

# SOLUTION
audit = orders.merge(
    products, on="product_code", how="left",
    validate="many_to_one", indicator=True,
)
unmatched = audit.loc[audit["_merge"].eq("left_only")]
repaired = pd.read_csv("problem_10_products_correct.csv")
result = orders.merge(
    repaired, on="product_code", how="left",
    validate="many_to_one", indicator=True,
)

# VERIFY
assert len(inner) == 4 and len(orders) == 6
assert unmatched["product_code"].tolist() == ["P102", "P104"]
assert result["order_id"].tolist() == orders["order_id"].tolist()
assert result["_merge"].eq("both").all()
assert result["product_name"].notna().all()
assert result["quantity"].sum() == orders["quantity"].sum()
