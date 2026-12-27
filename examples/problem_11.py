# SYMPTOM
import pandas as pd
df = pd.read_csv(
    "problem_11_cross_field_rules.csv",
    parse_dates=["start_date", "end_date", "retirement_date"],
)

# SOLUTION
rules = pd.DataFrame({
    "end_not_before_start": df["end_date"] >= df["start_date"],
    "retirement_age_review": (
        df["retirement_date"].isna() | df["age"].ge(18)
    ),
    "retirement_status_consistent": (
        df["retirement_date"].isna()
        | df["employment_status"].eq("RETIRED")
    ),
})
failures = df.loc[~rules.all(axis=1)].copy()

# VERIFY
assert failures["id"].tolist() == ["R2", "R3"]
assert (~rules).sum().to_dict() == {
    "end_not_before_start": 1,
    "retirement_age_review": 1,
    "retirement_status_consistent": 0,
}
assert rules.loc[df["id"].isin(["R1", "R4"])].all().all()
assert pd.Timestamp("2026-01-01") >= pd.Timestamp("2026-01-01")
