students = {
    "Toxir": {
        "phone": "991234567",
        "city": "Fergana"
    },
    "Sobir": {
        "phone": "901234567",
        "city": "Tashkent"
    },
    "Bakir": {
        "phone": "991234567",
        "city": "Fergana"
    },
    "Jalil": {
        "phone": "931234567",
        "city": "Andijan"
    }
}

for key, value in students.items():
    print(key, value["phone"], value["city"])

cities = set()
phones = set()
for value in students.values():
    cities.add(value["city"])
    phones.add(value["phone"])

print(cities)
print(phones)
