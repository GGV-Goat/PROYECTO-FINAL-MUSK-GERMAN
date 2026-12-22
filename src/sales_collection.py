class SalesCollection:
    def __init__(self, sales):
        self.sales = sales

    def sales_by_client(self, client_id):
        sales_clients = []
        for sale in self.sales:
            if client_id == sale.client_id:
                sales_clients.append(sale)
        return sales_clients

    def total_amount_by_client(self, client_id):
        amount_clients = []
        for sale in self.sales:
            if client_id == sale.client_id:
                amount_clients.append(sale.amount)
        return sum(amount_clients)
    
    def total_amount_by_category(self, category):
        amount_category = []
        for sale in self.sales:
            if category == sale.category:
                amount_category.append(sale.amount)
        return sum(amount_category)

    def average_sale_by_client(self, client_id):
        sales_client_id = self.sales_by_client(client_id)
        total_amount_by_client_id = self.total_amount_by_client(client_id)
        if len(sales_client_id) == 0 or total_amount_by_client_id == 0:
            average_sale = 0
        else:
            average_sale = total_amount_by_client_id / len(sales_client_id)
        return average_sale




