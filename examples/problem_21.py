# SYMPTOM
import pandas as pd
import json
from pathlib import Path
records = json.loads(Path("problem_21_orders.json").read_text())
orders_level = pd.DataFrame(records)
exploded = orders_level.explode("items", ignore_index=True)

# SOLUTION
real_items = exploded.loc[exploded["items"].notna()].copy()
real_items = real_items.reset_index(drop=True)
details = pd.json_normalize(real_items["items"])
items_level = pd.concat(
    [real_items[["order_id", "customer_id"]], details], axis=1
)

# VERIFY
assert len(exploded) == 4
assert orders_level["order_id"].is_unique
assert len(orders_level) == 3 and len(items_level) == 3
assert items_level["order_id"].nunique() == 2
assert items_level["sku"].tolist() == ["P1", "P2", "P3"]
assert items_level["qty"].sum() == 4
assert "O1003" in orders_level["order_id"].tolist()
