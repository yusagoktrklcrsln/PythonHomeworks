prices = {"tea": 80, "coffee": 120, "water": 0}
product = input().strip()
print(prices.get(product, "Not found"))