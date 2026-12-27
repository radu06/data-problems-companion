# SYMPTOM
import pandas as pd
from io import StringIO
df = pd.read_csv("problem_36_excel_auto_dates.csv", dtype="string")

# SOLUTION
csv_text = df.to_csv(index=False)
restored = pd.read_csv(StringIO(csv_text), dtype="string")
def same_codes(left, right):
    return left["code"].tolist() == right["code"].tolist()

# VERIFY
assert df["code"].tolist() == ["03-04", "1-12", "SEP1", "0007"]
assert same_codes(df, restored)
damaged = restored.copy()
damaged.loc[0, "code"] = "2026-03-04"
assert not same_codes(df, damaged)
