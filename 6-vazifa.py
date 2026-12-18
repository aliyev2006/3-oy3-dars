students = {
    "Toxir": {"Python", "C++", "English"},
    "Sobir": {"Python", "Java"},
    "Bakir": {"C++", "English", "Python"},
    "Jalil": {"Java", "English"}
}

for key, value in students.items():
    print(key, len(value))

subjects = set()
for value in students.values():
    for subject in value:
        subjects.add(subject)

print(subjects)

print(students["Toxir"].intersection(students["Bakir"]))

only_sobir = students["Sobir"]
for key, value in students.items():
    if key != "Sobir":
        only_sobir = only_sobir.difference(value)

print(only_sobir)
