import pandas as pd
from scipy.stats import ttest_ind
df = pd.read_csv("Luggage.csv")
t, p = ttest_ind(df["Wing A"], df["Wing B"], equal_var=False)
print("t:", t, "p:", p)
print("Reject H0: mean delivery times differ" if p < 0.05 else "Fail to reject H0: no difference in mean delivery times")
