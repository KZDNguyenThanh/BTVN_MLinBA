from bs4 import BeautifulSoup
# "dataProcess/datasets/SalesTransactions/SalesTransactions.txt"

with open("dataProcess/datasets/SalesTransactions/SalesTransactions.xml", encoding="utf-8") as file:
    data = file.read()
bs_data = BeautifulSoup(data, "xml")

Uelsample = bs_data.find_all("UelSample")
print(Uelsample)