# SYMPTOM
import pandas as pd
left = pd.read_csv("problem_26_left.csv", dtype="string")
right = pd.read_csv("problem_26_right.csv", dtype="string")
raw = left.merge(right, on="region_code", how="left", indicator=True)
diagnosis = left["region_code"].map(repr).tolist()

# SOLUTION
for frame in [left, right]:
    frame["region_code_original"] = frame["region_code"].copy()
    frame["region_code_normalized"] = (
        frame["region_code_original"].str.strip().str.normalize("NFC")
    )
    distinct_raw = frame.groupby(
        "region_code_normalized", dropna=False
    )["region_code_original"].nunique(dropna=False)
    if distinct_raw.gt(1).any():
        raise ValueError("Normalization collision requires review")
result = left.merge(
    right, on="region_code_normalized", how="left",
    validate="many_to_one", indicator=True,
    suffixes=("_left", "_right"),
)

# VERIFY
assert raw["_merge"].eq("left_only").sum() == 3
assert left["region_code_original"].ne(
    left["region_code_normalized"]
).sum() == 2
assert right["region_code_original"].ne(
    right["region_code_normalized"]
).sum() == 1
assert left["region_code_original"].iloc[2].endswith(chr(160))
assert result["_merge"].eq("both").all()
assert result["region_name"].tolist() == [
    "North", "South", "West", "Central"
]
