import json
import pandas as pd

def read_clients():
    with open("data/clients.json", encoding="utf-8") as archivo:
        data_clients = json.load(archivo)
    return data_clients

def read_sales():
    tabla = pd.read_csv("data/sales.csv")
    return tabla