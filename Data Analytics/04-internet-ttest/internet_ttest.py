import pandas as pd
from scipy.stats import ttest_1samp
t, p = ttest_1samp(pd.read_csv("InternetMobileTime.csv")["Minutes"], 144)
print("t:", t, "p:", p)
print("Reject H0: mean differs from 144" if p < 0.05 else "Fail to reject H0: no evidence mean differs from 144")
