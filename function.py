def add(a, b):
    return a + b


def greet(name):
    return f"Hello, {name}"


def annual_salary(salary):
    return salary * 12


def skill_count(skills):
    return len(skills)


def profile(name, profession):
    return name, profession


print(add(10, 20))
print(greet("Edberto"))
print(annual_salary(75000))
print(skill_count(["Python", "AWS", "SQL"]))
print(profile("Edberto", "AI Engineer"))
