import time


# Function to display current time
def current_time():
    """this should work"""
    print("\nCurrent Time:", time.strftime("%H:%M:%S"))


# Function to display current date
def current_date():
    """this should work current_date"""
    print("\nCurrent Date:", time.strftime("%d-%m-%Y"))


# Function to display day
def current_day():
    """this should work current_day"""
    print("\nCurrent Day:", time.strftime("%A"))


# Function to create a countdown
def countdown(seconds):
    """this should work countdown"""
    print("\nCountdown Started!")

    while seconds > 0:
        print(seconds)
        time.sleep(1)
        seconds -= 1

    print("Time's Up!")


# Function to create a stopwatch
def stopwatch():
    """this should stopwatch"""
    input("Press Enter to start stopwatch...")
    start = time.time()

    input("Press Enter to stop stopwatch...")
    end = time.time()

    elapsed = end - start
    print("Elapsed Time:", round(elapsed, 2), "seconds")


# Function to display menu
def display_menu():
    print("\n===== TIME UTILITY =====")
    print("1. Current Time")
    print("2. Current Date")
    print("3. Current Day")
    print("4. Countdown Timer")
    print("5. Stopwatch")
    print("6. Exit")


# Main function
def main():
    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            current_time()

        elif choice == "2":
            current_date()

        elif choice == "3":
            current_day()

        elif choice == "4":
            try:
                seconds = int(input("Enter countdown seconds: "))
                if seconds < 0:
                    print("Enter a positive number!")
                else:
                    countdown(seconds)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "5":
            stopwatch()

        elif choice == "6":
            print("Thank you for using Time Utility!")
            break

        else:
            print("Invalid choice! Try again.")


# Program execution
if __name__ == "__main__":
    main()
