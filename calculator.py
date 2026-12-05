
"""
SIMPLE CALCULATOR
Python Capstone Project

Topics: Functions and Exception Handling

Student: Nishant Ahlawat
Course: B.Tech CSE (AI & ML)
University: K.R. Mangalam University
"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Denominator cannot be zero.")
    return a / b


def modulus(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot perform modulus by zero!")
    return a % b


def power(a, b):
    return a ** b


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a number.")


def display_menu():
    print("\n========== SIMPLE CALCULATOR ==========")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exponentiation")
    print("7. Exit")
    print("=======================================")


def main():
    print("\nWelcome to Simple Calculator!")

    while True:
        display_menu()

        try:
            choice = input("Enter your choice (1-7): ")

            if choice == "7":
                print("Thank you for using the calculator!")
                break

            if choice not in ["1", "2", "3", "4", "5", "6"]:
                raise ValueError("Invalid menu choice!")

            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")

            if choice == "1":
                result = add(num1, num2)
                operation = "Addition"
            elif choice == "2":
                result = subtract(num1, num2)
                operation = "Subtraction"
            elif choice == "3":
                result = multiply(num1, num2)
                operation = "Multiplication"
            elif choice == "4":
                result = divide(num1, num2)
                operation = "Division"
            elif choice == "5":
                result = modulus(num1, num2)
                operation = "Modulus"
            else:
                result = power(num1, num2)
                operation = "Exponentiation"

            print("\n---------- RESULT ----------")
            print("Operation:", operation)
            print("First Number:", num1)
            print("Second Number:", num2)
            print("Result:", result)
            print("----------------------------")

        except ZeroDivisionError as error:
            print("Calculation Error:", error)
        except ValueError as error:
            print("Input Error:", error)
        except OverflowError:
            print("Error: Result is too large.")
        except KeyboardInterrupt:
            print("\nProgram interrupted.")
            break


if __name__ == "__main__":
    main()
