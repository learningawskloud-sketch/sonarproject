def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def main():
    print("Basic Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Choose an operation (1-4): ").strip()

    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))

        operations = {
            "1": ("+", add),
            "2": ("-", subtract),
            "3": ("*", multiply),
            "4": ("/", divide),
        }

        if choice not in operations:
            print("Invalid operation choice.")
            return

        symbol, operation = operations[choice]
        result = operation(first, second)
        print(f"{first} {symbol} {second} = {result}")
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()