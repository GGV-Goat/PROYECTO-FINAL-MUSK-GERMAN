class ClientCollection:
    def __init__(self, clients):
        self.clients = clients 

    def get_client_by_id(self, number):
        for client in self.clients:
            if number == client.client_id:
                return client
        return None

    def clients_by_country(self, country):
        list_clients_country = []
        for client in self.clients:
            if client.country == country:
                list_clients_country.append(client)
        return list_clients_country