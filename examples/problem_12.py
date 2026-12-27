# SYMPTOM
import pandas as pd
import json
from pathlib import Path
records = json.loads(Path("problem_12_json_states.json").read_text())
flat = pd.json_normalize(records)

# SOLUTION
rows = []
for record in records:
    profile = record["profile"]
    present = "phone" in profile
    value = profile.get("phone")
    if not present:
        state = "ABSENT"
    elif value is None:
        state = "NULL"
    elif value == "":
        state = "EMPTY"
    else:
        state = "VALUE"
    rows.append((record["id"], present, value, state))
result = pd.DataFrame(
    rows, columns=["id", "phone_present", "phone_raw", "phone_state"]
)

# VERIFY
assert flat["profile.phone"].isna().tolist() == [True, True, False]
assert result["phone_state"].tolist() == ["ABSENT", "NULL", "EMPTY"]
assert result["phone_present"].tolist() == [False, True, True]
assert result["id"].tolist() == [1, 2, 3]
