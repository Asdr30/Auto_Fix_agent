def final_total(prices, discount=0):
    subtotal = sum(prices)
    return round(subtotal * (1 - discount), 2)
