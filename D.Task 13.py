n = int(input())
products = {}
for _ in range(n):
    product, revenue = input().split()
    products[product] = int(revenue)

print(sum(products.values()))
for product, revenue in products.items():
    if revenue > 100:
        print(product)