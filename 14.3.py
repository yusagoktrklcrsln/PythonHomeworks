stock = {'pen': 5, 'book': 0, 'bag': 3}
total = 0
empty = []
for product, qty in stock.items():
    print(product, qty)
    total += qty
    if qty == 0:
        empty.append(product)
print('total =', total)
print('empty =', ', '.join(empty))
