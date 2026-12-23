import pandas as pd
from scipy.stats import f_oneway
df = pd.read_csv("AOVData.csv")
F, p = f_oneway(*[g["co_emissions"] for _, g in df.groupby("fuel_type")])
print("F:", F, "p:", p)
print("Reject H0: emissions depend on fuel type" if p < 0.05 else "Fail to reject H0: emissions do not depend on fuel type")
