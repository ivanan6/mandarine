import pandas as pd

df = pd.read_parquet("/Users/ivananikolic/mandarine/data/block1_train.parquet")

print(df.head())
print(df.shape)
print(df.columns)