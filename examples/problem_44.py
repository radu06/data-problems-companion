# SYMPTOM
import pandas as pd
df = pd.read_csv(
    "problem_44_tie_breaker.csv", parse_dates=["event_time"]
)
tied = df.duplicated(["customer_id", "event_time"], keep=False)

# SOLUTION
order = ["customer_id", "event_time", "sequence"]
assert df[order].notna().all().all()
assert not df.duplicated(order).any()
latest = df.sort_values(order).drop_duplicates(
    "customer_id", keep="last"
)

# VERIFY
assert tied.sum() == 4
selected = latest.set_index("customer_id")["status"]
assert selected.to_dict() == {
    "C001": "Approved", "C002": "Suspended"
}
shuffled = df.sample(frac=1, random_state=8)
again = shuffled.sort_values(order).drop_duplicates(
    "customer_id", keep="last"
)
pd.testing.assert_frame_equal(latest, again)
