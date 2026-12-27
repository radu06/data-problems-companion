# SYMPTOM
import pandas as pd
df = pd.read_csv("problem_40_encoding_corruption.csv", dtype="string")

# SOLUTION
reference = ["Ștefan", "Café", "Țara"]
same_text = df["corrupted"].eq(df["expected"])
review = df.loc[~same_text].copy()
source_bytes = "Café".encode("utf-8")
correct = source_bytes.decode("utf-8", errors="strict")
wrong = source_bytes.decode("cp1252", errors="strict")

# VERIFY
assert df["expected"].tolist() == reference
assert len(review) == 3
assert correct == "Café" and wrong == "CafÃ©"
assert wrong.encode("utf-8").decode("utf-8") == wrong
