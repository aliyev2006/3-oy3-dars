students = {
    "Toxir": ["coding", "reading", "swimming"],
    "Sobir": ["boxing", "reading"],
    "Bakir": ["swimming", "writing"],
    "Jalil": ["coding", "football", "reading"]
}

new_students = {}
for key, value in students.items():
    new_students[key] = len(value)

print(new_students)
