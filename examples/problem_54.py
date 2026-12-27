# SYMPTOM
import pandas as pd
import sqlite3
customers = pd.read_csv("problem_54_customers.csv")
exclusions = pd.read_csv("problem_54_exclusions.csv")
con = sqlite3.connect(":memory:")
customers.to_sql("customers", con, index=False)
exclusions.to_sql("exclusions", con, index=False)
bad = pd.read_sql_query("""
SELECT customer_id FROM customers
WHERE customer_id NOT IN
    (SELECT customer_id FROM exclusions)
""", con)

# SOLUTION
result = pd.read_sql_query("""
SELECT c.customer_id FROM customers AS c
WHERE NOT EXISTS (
    SELECT 1 FROM exclusions AS e
    WHERE e.customer_id = c.customer_id
)
ORDER BY c.customer_id
""", con)

# VERIFY
assert bad.empty
assert result["customer_id"].tolist() == [1, 3, 5]
assert exclusions["customer_id"].isna().sum() == 1
con.close()
