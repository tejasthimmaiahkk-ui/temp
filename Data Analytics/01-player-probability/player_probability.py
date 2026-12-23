import pandas as pd
df = pd.read_csv("players_info.csv")
for c in ["Gender", "battingstyle", "bowlingstyle", "position", "country_name"]:
    print(f"\n{c}:\n", df[c].value_counts(normalize=True))
