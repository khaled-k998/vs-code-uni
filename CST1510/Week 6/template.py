import pandas as pd

df = pd.read_csv("datasets.csv")
df["percent"] = (df["rows_loaded"] / df["rows_expected"]) * 100
print(df)
