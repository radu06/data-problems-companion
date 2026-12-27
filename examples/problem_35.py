# SYMPTOM
import pandas as pd
from decimal import Decimal
df = pd.read_csv("problem_35_excel_display.csv", dtype="string")

# SOLUTION
stored = df["stored_value"].map(Decimal)
displayed = df["displayed_value"].map(Decimal)
stored_total = sum(stored)
display_total = sum(displayed)

# VERIFY
assert stored_total == Decimal("20.344899")
assert display_total == Decimal("20.34")
assert stored_total - display_total == Decimal("0.004899")
