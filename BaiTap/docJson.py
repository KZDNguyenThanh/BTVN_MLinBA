import pandas as pd
df = pd.read_csv("dataProcess/datasets/SalesTransactions/SalesTransactions.json", encoding = "utf-8", dtype = "unicode")

print(df)