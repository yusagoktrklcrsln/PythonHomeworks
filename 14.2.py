prices = {'tea': 80, 'coffee': 120, 'juice': 100}
name = input('Product: ').strip().lower()
if name in prices:
    print(prices[name])
else:
    print('Not found')
