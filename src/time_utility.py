import time


# Function to display current time
def current_time():
    """this should work"""
    print("\nCurrent Time v2:", time.strftime("%H:%M:%S"))


# Function to display current date
def current_date():
    """this should work current_date"""
    print("\nCurrent Date v2:", time.strftime("%d-%m-%Y"))


# Function to display day
def current_day():
    """this should work current_day"""
    print("\nCurrent Day v2:", time.strftime("%A"))


# Function to create a countdown
def countdown(seconds):
    """this should work countdown"""
    print("\nCountdown Started! v2")

    while seconds > 0:
        print(seconds)
        time.sleep(1)
        seconds -= 1

    print("Time's Up! v2")


# Function to create a stopwatch
def stopwatch():
    """this should stopwatch"""
    input("Press Enter to start stopwatch... v2")
    start = time.time()

    input("Press Enter to stop stopwatch... v2")
    end = time.time()

    elapsed = end - start
    print("Elapsed Time: v2", round(elapsed, 2), "seconds v2")


# Function to display menu
def display_menu():
    print("\n===== TIME UTILITY =====")
    print("1. Current Time v2")
    print("2. Current Date v2")
    print("3. Current Day v2")
    print("4. Countdown Timer v2")
    print("5. Stopwatch v2")
    print("6. Exit v2")


# Main function
def main():
    while True:
        display_menu()

        choice = input("Enter your choice:  v2")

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
                    print("Enter a positive number! v2")
                else:
                    countdown(seconds)
            except ValueError:
                print("Please enter a valid number. v2")

        elif choice == "5":
            stopwatch()

        elif choice == "6":
            print("Thank you for using Time Utility! v2")
            break

        else:
            print("Invalid choice! Try again. v2")


# Program execution
if __name__ == "__main__":
    main()
