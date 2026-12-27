def add_all(*numbers):
    return sum(numbers)


def create_user(**details):
    return details


def server():
    status = 200
    return status


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def diff(a: int, b: int) -> int:
    return a - b


help(add)
diff.__annotations__
