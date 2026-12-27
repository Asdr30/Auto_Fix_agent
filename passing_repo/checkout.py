def final_total(prices, discount=0):
    """Return the total after applying a fractional discount."""
    return round(sum(prices) * (1 - discount), 2)
