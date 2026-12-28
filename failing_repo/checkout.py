def final_total(prices, discount):
    subtotal = sum(prices)
    return round(subtotal - discount, 2)