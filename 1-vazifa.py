students = {
    "Toxir": [5, 4, 3, 4, 4],
    "Sobir": [4, 5, 5, 4, 3],
    "Bakir": [3, 3, 4, 5, 5],
    "Jalil": [5, 5, 4, 5, 5]
}

new_students = {}
for key, value in students.items():
    s = 0
    for num in value:
        s += num
    new_students[key] = s

print(new_students)
