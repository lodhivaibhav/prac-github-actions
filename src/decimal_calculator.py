from decimal import Decimal, InvalidOperation


# Function for addition
def addition(a, b):
    return a + b


# Function for subtraction
def subtraction(a, b):
    return a - b


# Function for multiplication
def multiplication(a, b):
    return a * b


# Function for division
def division(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b


# Function to display menu
def display_menu():
    print("\n===== DECIMAL CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    print("6. Exit")


# Function to get numbers
def get_numbers():
    "added comments..."
    a = Decimal(input("Enter first decimal number: "))
    b = Decimal(input("Enter second decimal number: "))
    return a, b


# Main function
def main():
    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "5":
            print("Thank you for using the calculator!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice! Try again.")
            continue

        try:
            a, b = get_numbers()

            if choice == "1":
                result = addition(a, b)
            elif choice == "2":
                result = subtraction(a, b)
            elif choice == "3":
                result = multiplication(a, b)
            elif choice == "4":
                result = division(a, b)

            print("Result:", result)

        except InvalidOperation:
            print("Please enter valid decimal numbers.")


# Program execution
if __name__ == "__main__":
    main()
