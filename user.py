user = {
    "id": 101,
    "name": "Edberto",
    "profile": {"profession": "AI Engineer", "country": "Philippines"},
    "skills": ["Python", "AWS", "SQL"],
}

print(user["name"])
print(user["profile"]["profession"])
print(user["profile"]["country"])
print(user["skills"][0])
user["skills"].append("FastAPI")
user["profile"]["profession"] = "Backend Engineer"
print(user)
