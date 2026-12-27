# SYMPTOM
import pandas as pd
import numpy as np
wrong = pd.read_csv(
    "problem_39_locale_numbers.csv", sep=";", thousands=","
)

# SOLUTION
raw = pd.read_csv(
    "problem_39_locale_numbers.csv", sep=";", dtype="string"
)
parsed = pd.read_csv(
    "problem_39_locale_numbers.csv", sep=";", decimal=","
)

# VERIFY
assert raw["unit_price"].tolist() == [
    "1,234", "2,500", "12,750", "99,990"
]
np.testing.assert_allclose(
    parsed["unit_price"], [1.234, 2.5, 12.75, 99.99]
)
np.testing.assert_allclose(
    wrong["unit_price"], parsed["unit_price"] * 1000
)
assert parsed["unit_price"].between(0, 500).all()
