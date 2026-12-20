# Name: Ankit Raj
# ERP: RU-25-10216
# Unit: 2
# Question Number: 2.2

operation_count = 0


def track_operation():
    global operation_count
    operation_count += 1


def fibonacci(n):
    track_operation()
    if n <= 0:
        return []
    if n == 1:
        return [0]
    sequence = fibonacci(n - 1)
    sequence.append(sequence[-1] + (sequence[-2] if len(sequence) > 1 else 1))
    return sequence


def factorial(n):
    track_operation()
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(values):
    track_operation()
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


def binary_search(values, target, low=0, high=None):
    track_operation()
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    middle = (low + high) // 2
    if values[middle] == target:
        return middle
    if target < values[middle]:
        return binary_search(values, target, low, middle - 1)
    return binary_search(values, target, middle + 1, high)


def greet(message="Welcome to the functional toolkit", punctuation="!"):
    track_operation()
    return message + punctuation


def show_profile(name, course="Python"):
    track_operation()
    return f"Name: {name}, Course: {course}"


def transform_data(numbers):
    cleaned = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * 0.9, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return cleaned, evens, discounted, squared


while True:
    print("\n--- FUNCTIONAL DATA PIPELINE ---")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive list sum")
    print("4. Recursive binary search")
    print("5. Default and keyword arguments")
    print("6. Lambda, filter and map pipeline")
    print("0. Exit")
    choice = input("Enter choice: ").strip()

    try:
        if choice == "0":
            break
        elif choice == "1":
            n = int(input("How many terms? "))
            if n < 0 or n > 100:
                raise ValueError("Enter a value from 0 to 100.")
            print("Fibonacci:", fibonacci(n))
        elif choice == "2":
            print("Factorial:", factorial(int(input("Enter a non-negative integer: "))))
        elif choice == "3":
            numbers = list(map(int, input("Enter integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(numbers))
        elif choice == "4":
            numbers = sorted(map(int, input("Enter integers separated by spaces: ").split()))
            target = int(input("Enter value to search: "))
            print("Sorted list:", numbers)
            print("Index:", binary_search(numbers, target))
        elif choice == "5":
            print(greet())
            print(greet(punctuation=".", message="Hello"))
            print(show_profile(name=input("Enter name: "), course="Python Programming"))
        elif choice == "6":
            numbers = list(map(float, input("Enter numbers separated by spaces: ").split()))
            cleaned, evens, discounted, squared = transform_data(numbers)
            print("Cleaned values:", cleaned)
            print("Even values:", evens)
            print("After 10% discount:", discounted)
            print("Squared values:", squared)
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Input error:", error)

print("Total operations executed:", operation_count)
