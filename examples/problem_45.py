# SYMPTOM
import pandas as pd
df = pd.read_csv(
    "problem_45_status_history.csv", parse_dates=["event_time"]
)
physical_last = df.drop_duplicates("customer_id", keep="last")

# SOLUTION
order = ["customer_id", "event_time"]
assert df[order].notna().all().all()
assert not df.duplicated(order).any()
latest = df.sort_values(order).drop_duplicates(
    "customer_id", keep="last"
)

# VERIFY
physical_status = physical_last.set_index("customer_id")["status"]
assert physical_status.loc["C001"] == "Pending"
selected = latest.set_index("customer_id")
assert selected["status"].to_dict() == {
    "C001": "Suspended", "C002": "Active", "C003": "Closed"
}
pd.testing.assert_series_equal(
    selected["event_time"],
    df.groupby("customer_id")["event_time"].max(),
)
