import pandas as pd
df = pd.read_csv("laptops.csv", index_col=0)
print("Correlation with Price:\n", df.corr(numeric_only=True)["Price"].sort_values(ascending=False))
