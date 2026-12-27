"""
PYTHON CLASSES — REFERENCE CHEATSHEET

A reference for learning Object-Oriented Programming (OOP).

Examples are independent. Uncomment or copy an example
when you want to experiment with it.
"""


# ============================================================
# 1. CLASS AND OBJECT
# ============================================================

# A class is a blueprint for creating objects.
# An object is an instance of a class.


class BasicUser:
    pass


# Create an object:
# user = BasicUser()


# ============================================================
# 2. __init__ AND SELF
# ============================================================

# __init__ initializes an object's attributes.
# self refers to the current object.


class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def introduce(self):
        return f"My name is {self.name}."


# Example:
# user = User("Edberto", "edberto@example.com")
# print(user.name)
# print(user.introduce())


# ============================================================
# 3. ATTRIBUTES AND METHODS
# ============================================================

# Attributes store data.
# Methods define behavior.


class Employee:
    def __init__(self, name, monthly_salary):
        self.name = name
        self.monthly_salary = monthly_salary

    def annual_salary(self):
        return self.monthly_salary * 12


# Example:
# employee = Employee("Edberto", 50000)
# print(employee.annual_salary())


# ============================================================
# 4. INSTANCE AND CLASS ATTRIBUTES
# ============================================================

# Instance attributes belong to individual objects.
# Class attributes belong to the class.


class CompanyEmployee:
    company = "FlightDeck"

    def __init__(self, name):
        self.name = name


# Example:
# employee1 = CompanyEmployee("Edberto")
# employee2 = CompanyEmployee("Alice")
#
# print(employee1.name)
# print(employee2.name)
# print(employee1.company)


# ============================================================
# 5. INHERITANCE
# ============================================================

# A child class can reuse and extend a parent class.


class BaseUser:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"I'm {self.name}."


class AdminUser(BaseUser):
    def delete_user(self):
        return "User deleted."


# Example:
# admin = AdminUser("Edberto")
# print(admin.introduce())
# print(admin.delete_user())


# ============================================================
# 6. SUPER()
# ============================================================

# super() calls functionality from the parent class.


class ManagerUser(BaseUser):
    def __init__(self, name, department):
        super().__init__(name)
        self.department = department


# Example:
# manager = ManagerUser("Edberto", "Engineering")
# print(manager.name)
# print(manager.department)


# ============================================================
# 7. SPECIAL METHODS (DUNDER METHODS)
# ============================================================

# __str__ defines the human-readable representation.
# __repr__ defines the developer-oriented representation.
# __len__ supports len().
# __eq__ customizes == comparison.
# __add__ customizes + operation.


class PrintableUser:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"User: {self.name}"


# Example:
# user = PrintableUser("Edberto")
# print(user)


# ============================================================
# 8. PROPERTIES
# ============================================================

# @property allows a method to be accessed like an attribute.


class Product:
    def __init__(self, price):
        self.price = price

    @property
    def discounted_price(self):
        return self.price * 0.9


# Example:
# product = Product(1000)
# print(product.discounted_price)


# ============================================================
# 9. CLASS METHODS AND STATIC METHODS
# ============================================================

# Instance method: receives self.
# Class method: receives cls.
# Static method: receives neither automatically.


class UserUtilities:
    user_count = 0

    @classmethod
    def get_user_count(cls):
        return cls.user_count

    @staticmethod
    def is_valid_name(name):
        return isinstance(name, str) and bool(name.strip())


# Example:
# print(UserUtilities.get_user_count())
# print(UserUtilities.is_valid_name("Alice"))


# ============================================================
# 10. DATACLASSES
# ============================================================

# Dataclasses reduce boilerplate for data-focused classes.
# They generate methods such as __init__ and __repr__.


from dataclasses import dataclass


@dataclass
class UserProfile:
    name: str
    email: str
    age: int


# Example:
# profile = UserProfile("Edberto", "edberto@example.com", 25)
# print(profile.name)
# print(profile)


# ============================================================
# LEARNING PRIORITY
# ============================================================

# 1. Classes and objects
# 2. self and __init__
# 3. Attributes and methods
# 4. Instance vs class attributes
# 5. Inheritance and super()
# 6. Special methods
# 7. Properties
# 8. Class methods and static methods
# 9. Dataclasses
#
# Remember:
# Learn the basics first.
# Revisit advanced concepts when a real project requires them.
