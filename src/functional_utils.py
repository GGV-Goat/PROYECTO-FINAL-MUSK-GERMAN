def filter_sales_by_category(sales, category):
    list_sales_category = list(filter(lambda sale: sale.category == category, sales))
    return list_sales_category

def filter_sales_by_date(sales, start_date, end_date):
    list_sales_date = list(filter(lambda sale: sale.date >= start_date and sale.date <= end_date, sales))
    return list_sales_date