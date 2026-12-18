students = {
    "Toxir": ["991234567", "951112233"],
    "Sobir": ["991234567", "901234567"],
    "Bakir": ["951112233", "931112233"]
}

phones = set()
for value in students.values():
    for phone in value:
        phones.add(phone)

print(phones)
