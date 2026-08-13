import pandas as pd

df = pd.read_csv("data/raw/calories.csv")
print(df.shape)
print(df.head())
print(df.columns.tolist())