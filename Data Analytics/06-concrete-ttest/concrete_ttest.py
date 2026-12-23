import pandas as pd
from scipy.stats import ttest_rel
df = pd.read_csv("Concrete.csv")
t, p = ttest_rel(df["2 days"], df["7 days"], alternative="less")
print("t:", t, "p:", p)
print("Reject H0: strength at 2 days is lower" if p < 0.01 else "Fail to reject H0: no evidence strength at 2 days is lower")
