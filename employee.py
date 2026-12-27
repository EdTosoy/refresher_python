employee = {"name": "Edberto", "profession": "AI Engineer", "salary": 75000}
print(employee.get("name"))
print(employee.get("salary"))
employee["salary"] = 90000
employee["country"] = "Philippines"
employee["skills"] = ["Python", "AWS", "SQL"]

print(employee.keys())
print(employee)
