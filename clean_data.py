import pandas as pd

df = pd.read_csv("data/raw.csv")
before = len(df)
df = df[df["amount"] >= 0]
df.to_csv("data/clean.csv", index=False)
print(f"Removed {before - len(df)} negative rows. Clean rows: {len(df)}")
