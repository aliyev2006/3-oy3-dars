courses = {
    "Python": {"Toxir", "Sobir", "Bakir", "Jalil"},
    "Java": {"Sobir", "Jalil", "Anvar"},
    "Frontend": {"Toxir", "Bakir", "Anvar"}
}

python = courses["Python"]
java = courses["Java"]
frontend = courses["Frontend"]

print(python.union(java).union(frontend))
print(python.intersection(java))
print(python.difference(java).difference(frontend))
print(java.intersection(frontend))

for key, value in courses.items():
    print(key, len(value))
