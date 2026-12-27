# SYMPTOM
import pandas as pd
from io import StringIO
df = pd.read_csv(
    "problem_32_source.csv", dtype={"code": "string"},
    parse_dates=["event_date"],
)
region_type = pd.CategoricalDtype(
    ["North", "South", "East"], ordered=True
)
df["region"] = df["region"].astype(region_type)
csv_text = df.to_csv(index=False)
default = pd.read_csv(StringIO(csv_text))

# SOLUTION
restored = pd.read_csv(
    StringIO(csv_text), dtype={"code": "string"},
    parse_dates=["event_date"],
)
restored["region"] = restored["region"].astype(region_type)

# VERIFY
assert default["code"].tolist() == [12, 45, 100]
assert restored["code"].tolist() == ["0012", "0045", "0100"]
assert restored["region"].cat.categories.tolist() == [
    "North", "South", "East"
]
assert restored["region"].cat.ordered
pd.testing.assert_frame_equal(df, restored)
