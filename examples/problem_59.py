# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_59_empty_selection.csv")
west = df.loc[df["region"].eq("West")]
condition_passes = (west["amount"] > 0).all()

# SOLUTION
def validate_amounts(selected):
    if selected.empty:
        raise ValueError("Expected records, found none")
    if selected["amount"].isna().any():
        raise ValueError("Missing amount")
    if not selected["amount"].gt(0).all():
        raise ValueError("Nonpositive amount")

# VERIFY
assert west.empty and condition_passes
try:
    validate_amounts(west)
except ValueError as error:
    assert str(error) == "Expected records, found none"
else:
    raise AssertionError("Empty population was accepted")
validate_amounts(df.loc[df["region"].eq("North")])
