# SYMPTOM
import pandas as pd
import json
from pathlib import Path
records = json.loads(Path("problem_20_json_grain.json").read_text())
cartesian = pd.DataFrame(records).explode("items").explode("payments")

# SOLUTION
orders = pd.DataFrame(records).drop(columns=["items", "payments"])
items = pd.json_normalize(records, "items", ["order_id"])
payments = pd.json_normalize(records, "payments", ["order_id"])
items["line_no"] = items.groupby("order_id").cumcount() + 1

# VERIFY
assert len(cartesian) == 4
assert cartesian["total"].sum() == 120
assert orders["order_id"].is_unique
assert not items.duplicated(["order_id", "line_no"]).any()
assert not payments.duplicated(["order_id", "payment_id"]).any()
assert len(orders) == 1 and len(items) == len(payments) == 2
assert orders["total"].sum() == payments["amount"].sum() == 30
assert items["qty"].sum() == 3
