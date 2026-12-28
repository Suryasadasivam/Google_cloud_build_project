def total_revenue(orders):
    """Add up the amounts of all orders."""
    return sum(order["amount"] for order in orders)


if __name__ == "__main__":
    orders = [{"id": 1, "amount": "100"}, {"id": 2, "amount": 250}]
    print("Total revenue:", total_revenue(orders))
