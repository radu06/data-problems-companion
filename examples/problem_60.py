# SYMPTOM
import pandas as pd
batch = pd.read_csv("problem_60_idempotent_load.csv")
naive = pd.concat([batch, batch], ignore_index=True)

# SOLUTION
def apply_batch(target, incoming):
    combined = pd.concat([target, incoming], ignore_index=True)
    key = "source_event_id"
    if combined[key].isna().any():
        raise ValueError("Missing idempotency key")
    distinct = combined.drop_duplicates()
    if distinct[key].duplicated().any():
        raise ValueError("Conflicting payload for an existing key")
    return distinct.reset_index(drop=True)

once = apply_batch(batch.iloc[:0], batch)
twice = apply_batch(once, batch)

# VERIFY
assert len(naive) == 6
pd.testing.assert_frame_equal(once, twice)
assert twice["source_event_id"].tolist() == ["E001", "E002", "E003"]
new = batch.iloc[[0]].assign(source_event_id="E004")
assert len(apply_batch(twice, new)) == 4
conflict = batch.iloc[[0]].assign(amount=999)
try:
    apply_batch(twice, conflict)
except ValueError:
    pass
else:
    raise AssertionError("Conflicting replay was accepted")
