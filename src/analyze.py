import json
import pandas as pd
from src.client import Client
from src.sale import Sale

def read_clients():
    with open("data/clients.json", encoding="utf-8") as archivo:
        data_clients = json.load(archivo)
    return data_clients

def read_sales():
    tabla = pd.read_csv("data/sales.csv")
    return tabla

def create_clients(rows):
    list_objects_client = []
    for data_client in rows:
        list_objects_client.append(Client(data_client["client_id"], data_client["name"], data_client["country"], data_client["signup_date"]))
    return list_objects_client

def create_sales(table):
    list_objects_sale = []
    list_sales = table.to_dict("records")
    for list_sale in list_sales:
        list_objects_sale.append(Sale(list_sale["sale_id"], list_sale["client_id"], list_sale["product"], list_sale["category"], list_sale["amount"], list_sale["date"]))
    return list_objects_sale

