import json
import pandas as pd
from src.client import Client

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

# TAREA: crear los objetos Client (en src/analyze.py)
#
# 1. Importa la clase Client arriba del todo
#
# 2. Crea la función create_clients(rows), debajo de read_sales
#    - Recibe: la lista de diccionarios que devuelve read_clients()
#    - Devuelve: una lista de objetos Client
#    - Claves de cada diccionario: client_id, name, country, signup_date
#    - Es el mismo orden que en el __init__ de Client
#
# 3. No pongas ningún print en el archivo

