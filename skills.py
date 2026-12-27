skills = ["Python", "SQL", "AWS"]
skills.append("FastAPI")
skills.append("Docker")
skills[1] = "PostgreSQL"
skills.pop()
print(skills)
print(skills.__len__())
