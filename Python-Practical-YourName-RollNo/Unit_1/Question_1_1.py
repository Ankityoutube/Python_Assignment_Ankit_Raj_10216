# Name: Ankit Raj
# ERP: RU-25-10216
# Unit: 1
# Question Number: 1.1

import math


def prime_check(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def prime_factors(n):
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


def is_armstrong(n):
    digits = str(abs(n))
    power = len(digits)
    return sum(int(digit) ** power for digit in digits) == n


def is_palindrome(n):
    return str(n) == str(n)[::-1]


def gcd_lcm(a, b):
    gcd_value = math.gcd(a, b)
    lcm_value = abs(a * b) // gcd_value if gcd_value else 0
    return gcd_value, lcm_value


def pyramid(rows):
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


while True:
    print("\n--- MENU-DRIVEN NUMBER AND PATTERN SUITE ---")
    print("1. Prime check and prime factors")
    print("2. Armstrong and palindrome check")
    print("3. GCD and LCM")
    print("4. Numeric pyramid")
    print("5. Future option")
    print("0. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid integer choice.")
        continue

    if choice == 0:
        print("Program ended.")
        break
    elif choice == 1:
        try:
            number = int(input("Enter a positive integer: "))
            if number <= 0:
                print("Number must be positive.")
                continue
            print("Prime:", "Yes" if prime_check(number) else "No")
            print("Prime factors:", prime_factors(number))
        except ValueError:
            print("Invalid number.")
            continue
    elif choice == 2:
        try:
            number = int(input("Enter an integer: "))
            print("Armstrong:", "Yes" if is_armstrong(number) else "No")
            print("Palindrome:", "Yes" if is_palindrome(number) else "No")
        except ValueError:
            print("Invalid number.")
            continue
    elif choice == 3:
        try:
            a = int(input("Enter first integer: "))
            b = int(input("Enter second integer: "))
            gcd_value, lcm_value = gcd_lcm(a, b)
            print("GCD:", gcd_value)
            print("LCM:", lcm_value)
        except ValueError:
            print("Invalid integer.")
            continue
    elif choice == 4:
        try:
            rows = int(input("Enter number of rows (1-20): "))
            if not 1 <= rows <= 20:
                print("Rows must be between 1 and 20.")
                continue
            pyramid(rows)
        except ValueError:
            print("Invalid row count.")
            continue
    elif choice == 5:
        pass
        print("This option is reserved for future use.")
    else:
        print("Invalid choice. Try again.")
        continue
