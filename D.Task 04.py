stock = {"pen": 5, "book": 3}
item, qty = input().split()
new_pen = int(input())
stock[item] = int(qty)
stock["pen"] = new_pen
removed = stock.pop("book")
print(removed)
print(stock)