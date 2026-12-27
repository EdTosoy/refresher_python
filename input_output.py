# Write (creates or overwrites)
with open("example.txt", "w", encoding="utf-8") as file:
    file.write("Hello Python!")

# Read
with open("example.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)


# file modes:
#     r : read,
#     w : write,
#     a : append,
#     x : create; fails if file exists
#     b : binary mode,
#     t : text mode(default),
#     + : Reading and writing


# Reading large files
def process(line):
    print(line.strip())


with open("large.txt", encoding="utf-8") as file:
    for line in file:
        process(line)


import json

user = {"name": "Edberto", "profession": "AI Engineer", "skills": ["Python", "AWS"]}


# Python dictionary → JSON string
json_data = json.dumps(user, indent=4)
print(json_data)

# JSON string → Python dictionary
restored_user = json.loads(json_data)
print(restored_user["name"])

# Save Python object to JSON file
with open("user.json", "w", encoding="utf-8") as file:
    json.dump(user, file, indent=4)

# Load JSON file into Python object
with open("user.json", encoding="utf-8") as file:
    user_data = json.load(file)

from pathlib import Path

file_path = Path("user.json")

print(file_path.exists())
print(file_path.name)
print(file_path.suffix)
