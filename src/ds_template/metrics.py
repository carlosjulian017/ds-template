def average_ticket(sales=None):
    if sales == None:
        sales = []
    elif type(sales) == int:
        sales = [sales]
    total = sum(sales)
    count = len(sales)
    return total / count
