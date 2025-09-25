import pandas as pd
df = pd.read_csv("dataProcess/datasets/SalesTransactions/SalesTransactions.txt", encoding = "utf-8", dtype = "unicode", sep ="\t")

print(df)