# SYMPTOM
import pandas as pd
from decimal import Decimal
df = pd.read_csv("problem_31_sql_decimal.csv", dtype="string")
as_float = df["amount"].astype(float)

# SOLUTION
exact = df["amount"].map(Decimal)
serialized = exact.map(lambda value: format(value, ".6f"))
restored = serialized.map(Decimal)

# VERIFY
assert exact.iloc[0] == Decimal("12345678901234.123456")
assert Decimal(str(as_float.iloc[0])) != exact.iloc[0]
assert restored.tolist() == exact.tolist()
assert serialized.tolist() == df["amount"].tolist()
