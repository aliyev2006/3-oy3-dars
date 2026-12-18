students = {
    "Toxir": ["coding", "reading", "swimming"],
    "Sobir": ["boxing", "reading"],
    "Bakir": ["swimming", "writing"],
    "Jalil": ["coding", "football"]
}

hobbies = set()
for value in students.values():
    for hobby in value:
        hobbies.add(hobby)

print(hobbies)
