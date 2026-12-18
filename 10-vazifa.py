students = {
    "Toxir": {
        "age": 17,
        "grades": [5, 4, 5, 3],
        "hobbies": ["coding", "football", "reading"]
    },
    "Sobir": {
        "age": 18,
        "grades": [4, 5, 4, 5],
        "hobbies": ["football", "swimming"]
    },
    "Bakir": {
        "age": 17,
        "grades": [3, 4, 5, 4],
        "hobbies": ["coding", "swimming", "reading"]
    }
}

for key, value in students.items():
    print(key, value["age"])

for key, value in students.items():
    s = 0
    for num in value["grades"]:
        s += num
    print(key, s)

for key, value in students.items():
    print(key, len(value["hobbies"]))

hobbies = set()
for value in students.values():
    for hobby in value["hobbies"]:
        hobbies.add(hobby)

print(hobbies)

toxir = set(students["Toxir"]["hobbies"])
bakir = set(students["Bakir"]["hobbies"])
print(toxir.intersection(bakir))

ages = set()
for value in students.values():
    ages.add(value["age"])

print(ages)
