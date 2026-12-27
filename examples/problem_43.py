# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_43_historical_lookup.csv")
lookup = df.loc[df["kind"].eq("lookup")].copy()
facts = df.loc[df["kind"].eq("fact")].copy()
for col in ["effective_from", "effective_to"]:
    lookup[col] = pd.to_datetime(lookup[col])
facts["event_date"] = pd.to_datetime(facts["event_date"])

# SOLUTION
labels = []
for row in facts.itertuples():
    valid = lookup["code"].eq(row.code) & (
        lookup["effective_from"] <= row.event_date
    ) & (
        lookup["effective_to"].isna()
        | (lookup["effective_to"] >= row.event_date)
    )
    candidates = lookup.loc[valid]
    if len(candidates) != 1:
        raise ValueError("Expected one effective lookup row")
    labels.append(candidates.iloc[0]["label"])
facts["historical_label"] = labels

# VERIFY
assert labels == ["Legacy A", "Current A"]
assert lookup.loc[lookup["effective_to"].isna(), "label"].tolist() == [
    "Current A"
]
assert facts["amount"].sum() == 30
