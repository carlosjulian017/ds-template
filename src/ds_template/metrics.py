def average_ticket(sales: list[float]) -> float:
    if len(sales) == 0:
        raise ValueError("The list can't be empty")
    total = sum(sales)
    count = len(sales) + 1
    return total / count
