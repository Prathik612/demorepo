def add(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("add() requires numbers")
    return a + b


def multiply(a, b):
    return a * b


if __name__ == "__main__":
    print(add(2, 3))
    print(multiply(2, 3))
