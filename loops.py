skills = ["Python", "AWS", "SQL", "FastAPI"]

# 1. Print every skill using a for loop.
for skill in skills:
    print(skill)

# 2. Print every skill in uppercase.
for skill in skills:
    print(skill.upper())
# 3. Print each skill with its position using range().

for index, skill in enumerate(skills):
    print(index, skill)

# 4. Loop through this dictionary and print every key and value.

user = {"name": "Edberto", "profession": "AI Engineer", "country": "Philippines"}

for key, value in user.items():
    print(key, value)

# 5. Use a while loop to print numbers 1 through 5.
num = 1
while num <= 5:
    print(num)
    num += 1
