import pandas as pd
df=pd.read_csv("heart.csv")
df=df.drop_duplicates()
print("Length of unique values are",len(df))
print(df.head())
print(df.columns)
df=df.dropna()
print(list(df['target']).count(1))
print(list(df['target']).count(0))
    