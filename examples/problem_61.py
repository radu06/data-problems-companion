# SYMPTOM
import pandas as pd
df = pd.read_csv(
    "problem_61_api_pagination.csv", parse_dates=["updated_at"]
)
order = ["updated_at", "id"]
before = df.loc[df["state"].eq("before")].sort_values(
    order, ascending=False
)
after = df.loc[df["state"].eq("after")].sort_values(
    order, ascending=False
)
first = before.iloc[:3]
offset_ids = first["id"].tolist() + after.iloc[3:6]["id"].tolist()

# SOLUTION
last = first.iloc[-1]
older = (after["updated_at"] < last["updated_at"]) | (
    after["updated_at"].eq(last["updated_at"])
    & (after["id"] < last["id"])
)
second = after.loc[older].head(3)
cursor_ids = first["id"].tolist() + second["id"].tolist()

# VERIFY
assert offset_ids == ["A", "B", "C", "C", "D", "E"]
assert cursor_ids == ["A", "B", "C", "D", "E", "F"]
assert len(cursor_ids) == len(set(cursor_ids)) == 6
assert "X" not in cursor_ids
