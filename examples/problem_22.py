# SYMPTOM
import pandas as pd
orders = pd.read_csv("problem_22_orders.csv", dtype="string")
items = orders.assign(
    product_code=orders["product_codes"].str.split("|")
).explode("product_code", ignore_index=True)

# SOLUTION
orders_level = orders.copy()
items_level = items.copy()
order_count = items_level["order_id"].nunique()
item_count = len(items_level)

# VERIFY
assert orders_level["order_id"].is_unique
assert len(orders_level) == order_count == 4
assert item_count == 7
assert items_level["product_code"].notna().all()
assert not items_level.duplicated(["order_id", "product_code"]).any()
assert items_level.groupby("order_id").size().to_dict() == {
    "O1001": 2, "O1002": 1, "O1003": 3, "O1004": 1
}
