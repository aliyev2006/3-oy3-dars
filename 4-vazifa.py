students = {
    "Toxir": ["coding", "reading", "swimming"],
    "Sobir": ["boxing", "reading", "coding"],
    "Bakir": ["swimming", "writing", "coding"],
    "Jalil": ["coding", "football", "reading"]
}

toxir = set(students["Toxir"])
sobir = set(students["Sobir"])
bakir = set(students["Bakir"])
jalil = set(students["Jalil"])

print(toxir.intersection(sobir))
print(toxir.intersection(bakir))
print(sobir.intersection(jalil))
