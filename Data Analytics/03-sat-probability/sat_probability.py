import pandas as pd
s = pd.read_csv("sat_score.csv")["SAT_Score"]
print("P(score < 800):", (s < 800).mean())
print("P(score > 1300):", (s > 1300).mean())
