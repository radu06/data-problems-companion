# SYMPTOM
import pandas as pd
from pandas.api.types import is_string_dtype
df = pd.read_csv(
    "problem_58_string_columns.csv",
    dtype={"customer_id": "string", "city": "string"},
)
object_only = df.select_dtypes(include=["object"]).columns.tolist()
mixed = pd.Series(["abc", 17], dtype=object)

# SOLUTION
text_columns = ["customer_id", "city"]
for col in text_columns:
    values = df[col].dropna()
    if not values.empty and not is_string_dtype(values):
        raise TypeError(f"Non-text values in {col}")
selected = df[text_columns].copy()

# VERIFY
assert object_only == []
assert is_string_dtype(mixed.dtype)
assert not is_string_dtype(mixed)
assert selected.columns.tolist() == text_columns
assert selected["city"].tolist() == ["Bucharest", "Cluj-Napoca", "Iasi"]
assert "amount" not in selected.columns
