# SYMPTOM
import pandas as pd
import numpy as np
kg = pd.read_csv("problem_33_weights_kg.csv")
grams = pd.read_csv("problem_33_weights_g.csv")
meaningless = pd.concat([kg, grams])["weight"].sum()

# SOLUTION
kg = kg.assign(source_unit="kg", weight_kg=kg["weight"])
grams = grams.assign(source_unit="g", weight_kg=grams["weight"] / 1000)
combined = pd.concat([kg, grams], ignore_index=True)

# VERIFY
assert np.isclose(meaningless, 2002.0)
assert combined["source_unit"].isin(["kg", "g"]).all()
assert combined["item_id"].is_unique
assert np.isclose(combined["weight_kg"].sum(), 4.0)
assert combined["weight_kg"].tolist() == [1.2, 0.8, 0.75, 1.25]
