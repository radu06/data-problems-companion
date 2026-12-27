# SYMPTOM
import pandas as pd
import csv
with open(
    "problem_37_duplicate_headers.csv", newline="", encoding="utf-8"
) as source:
    header = next(csv.reader(source))
df = pd.read_csv("problem_37_duplicate_headers.csv")

# SOLUTION
assert header == ["customer_id", "status", "status"]
df = df.rename(columns={
    "status": "account_status",
    "status.1": "verification_status",
})

# VERIFY
assert df.columns.tolist() == [
    "customer_id", "account_status", "verification_status"
]
assert df["account_status"].tolist() == ["active", "inactive"]
assert df["verification_status"].tolist() == ["verified", "pending"]
assert df.columns.is_unique
