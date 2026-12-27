# SYMPTOM
import pandas as pd
from decimal import Decimal
a = pd.read_csv("problem_30_parquet_schema_a.csv", dtype="string")
b = pd.read_csv("problem_30_parquet_schema_b.csv", dtype="string")
schema_a = {"customer_id": "string[3]", "amount": "decimal(20,6)"}
schema_b = {"customer_id": "integer", "amount": "decimal(18,2)"}

# SOLUTION
incompatible = [
    key for key in schema_a if schema_a[key] != schema_b[key]
]
def check_partition(schema):
    if schema != schema_a:
        raise ValueError("Partition requires an approved migration")

check_partition(schema_a)

# VERIFY
assert incompatible == ["customer_id", "amount"]
try:
    check_partition(schema_b)
except ValueError:
    pass
else:
    raise AssertionError("Incompatible partition was accepted")
assert a["customer_id"].tolist() == ["001", "002"]
assert b["customer_id"].tolist() == ["1", "3"]
assert a["amount"].map(Decimal).tolist() == [
    Decimal("12.340000"), Decimal("5.000000")
]
