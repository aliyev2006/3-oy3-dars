products = {
    "olma": 12000,
    "banan": 25000,
    "uzum": 18000,
    "anor": 22000,
    "nok": 15000
}

names = set(products.keys())
print(names)

prices = set(products.values())
print(prices)

for key, value in products.items():
    print(key, value)

products["gilos"] = 30000
print(products)
