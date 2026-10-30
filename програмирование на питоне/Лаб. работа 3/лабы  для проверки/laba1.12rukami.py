def merge_baskets(basket1, basket2):
    merged = basket1.copy()

    for item, count in basket2.items():
        if item in merged:
            merged[item] += count
        else:
            merged[item] = count

    return merged


cart1 = {"яблоки": 3, "бананы": 2, "молоко": 1}
cart2 = {"бананы": 5, "хлеб": 2, "молоко": 2}

result = merge_baskets(cart1, cart2)
print(result)