# SYMPTOM
import pandas as pd
customers = pd.read_csv("problem_55_customers.csv")
customers = customers.set_index("customer_id")
scores = pd.read_csv("problem_55_scores.csv")
wrong = customers.copy()
wrong["score"] = scores["score"]
positional = customers.copy()
positional["score"] = scores["score"].to_numpy()

# SOLUTION
result = customers.reset_index().merge(
    scores, on="customer_id", how="left", validate="one_to_one"
)

# VERIFY
assert wrong["score"].isna().all()
assert positional.loc[101, "score"] == 88
assert len(result) == len(customers) == 3
assert result.set_index("customer_id")["score"].to_dict() == {
    101: 95, 102: 91, 103: 88
}
