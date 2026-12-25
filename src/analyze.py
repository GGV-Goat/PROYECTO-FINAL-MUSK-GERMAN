import json
import pandas as pd
from src.client import Client
from src.sale import Sale
from src.client_collection import ClientCollection
from src.sales_collection import SalesCollection
from src.functional_utils import filter_sales_by_category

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

def merge_clients_sales(rows, table):
    table_rows =  pd.DataFrame(rows)
    combined = table.merge(table_rows, on="client_id")
    return combined

def top_client_by_category(clients, sales, category):
    list_category = filter_sales_by_category(sales, category)
    number_sales_client_category = {}
    for client in clients:
        number_sales_client_category[client.name] = 0
    for sale in list_category: #Antes estaba mal, porque creia que list_category contenia los procustos, y no, contiene los sales de esa categoria
            for client in clients:
                if sale.client_id == client.client_id:
                    number_sales_client_category[client.name] += 1
    top_client_category = 0
    best_client_category = {"name": None} #Lo cambio por 0 porque es mejor y no hay tanto lio,  ahora lo del primero si hay empate se cumple
    for client in clients:
        if number_sales_client_category[client.name] > top_client_category:
            top_client_category = number_sales_client_category[client.name]
            best_client_category["name"] = client.name
    return best_client_category["name"]



def generate_report():
    clients = create_clients(read_clients()) #Es una lista de objetos, tiene los objetos de cada cliente
    sales = create_sales(read_sales()) #Es una lista de objetos, tiene todos los valores de sale
    client_collection = ClientCollection(clients) #Es un objeto de la lista de objetos (client), sirve para aplicar sus métodos
    sale_collection = SalesCollection(sales) #Es un objeto con una lista de objetos, permite aplicar sus métodos

    total_clients = len(clients)
    total_sales = len(sales) 

    total_revenue_all = []
    for total_sale in sales: #total_sale seria un objeto de la lista de sales
        total_revenue_all.append(total_sale.amount)  #Y ya lo llamo como deberia llamarse self.amount = amount, y el self se sustituye por el nombre

    total_revenue = sum(total_revenue_all)

    dictionary_clients = []
    high_spending_clients = []
    top_client_by_country = {}

    def higher_top_client_by_country(client):
        def find_id_by_name(name):
            for client in clients:
                if client.name == name:
                    return client.client_id
        if client.country not in top_client_by_country:
            return client.name
        elif client.country in top_client_by_country:
            if sale_collection.total_amount_by_client(find_id_by_name(top_client_by_country[client.country])) < total_amount_client:
                return client.name
            else: 
                return top_client_by_country[client.country]

    for client in clients:#clients es la lista de objetos de los clientes, y client seia cada objeto

        total_amount_client = sale_collection.total_amount_by_client(client.client_id)
        total_sales_client = len(sale_collection.sales_by_client(client.client_id))
        average_sale_client = round(sale_collection.average_sale_by_client(client.client_id), 2)

        dictionary_clients.append({
            "client_id": client.client_id, 
            "name": client.name, 
            "total_spent": total_amount_client, 
            "sale_count": total_sales_client, 
            "average_sale": average_sale_client})
        
        if total_amount_client > 500:
            high_spending_clients.append(client.name)

        top_client_by_country[client.country] = higher_top_client_by_country(client)

    table_merged = merge_clients_sales(read_clients(), read_sales())
    sales_category = table_merged.groupby("category")["amount"].sum()
    sales_by_category = sales_category.to_dict()

    monthly_sales_old = table_merged
    month_date = pd.to_datetime(monthly_sales_old["date"])
    monthly_sales_old["month"] = month_date.dt.to_period("M").astype(str)
    monthly_sales_not_dictionary = monthly_sales_old.groupby("month")["amount"].sum()
    monthly_sales = monthly_sales_not_dictionary.to_dict()

              
    return {
        "summary": {
            "total_clients": total_clients,
            "total_sales": total_sales,
            "total_revenue": total_revenue
            },
        "clients": dictionary_clients,
        "high_spending_clients": high_spending_clients,
        "top_client_by_country": top_client_by_country,
        "sales_by_category": sales_by_category, 
        "monthly_sales": monthly_sales
        }

def save_report(report):
    with open("final_report.json", "w", encoding="utf-8") as archivo:
        json.dump(report, archivo, indent=4)


if __name__ == "__main__":
    save_report(generate_report())
