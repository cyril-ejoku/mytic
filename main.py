# ===========================================================
# 1. APPLICATION CONFIGURATION
# ===========================================================
APP_NAME = "MYTIC"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "Football Performance Tracker"

# User information
user_name = "Cyril"
user_position = "Winger"

# Application state
running = True


# ===========================================================
# 2. APPLICATION HEADER
# ===========================================================
def display_header():
    """
    Display the application name and introductory information
    """

    print("=" * 55)
    print(f"{APP_NAME:^55}")
    print(f"{APP_DESCRIPTION:^55}")
    print(f"Version: {APP_VERSION:^45}")
    print("=" * 55)

    print(f"\nWelcome, {user_name}!")
    print(f"Playing Position: {user_position}")
    print("=" * 55)

# ===========================================================
# 3. APPLICATION MENU
# ===========================================================
def display_menu():
    """
    Display the available application menu options
    """

    print("\nMAIN MENU")
    print("=" * 55)

    print("1. Daily Football Training")
    print("2. Daily Yoga & Stretching")
    print("3. Daily Water Consumption")
    print("4. Match Performance")
    print('-' * 55)

    print("5. Weekly Performance Analysis")
    print("6. Monthly Performance Analysis")
    print('-' * 55)

    print("0. Exit Application")


# ===========================================================
# 4. MENU OPERATIONS
# ===========================================================
def process_choice(choice):
    """
    Process the user's menu selection.

    Arguments:
        choice (str): The selected menu option
    """
    global running

    if choice == "1":
        print("\n[FOOTBALL TRAINING]")
        print("Training module will be implemented in Stage 2")
    elif choice == "2":
        print("\n[YOGA & STRETCHING]")
        print("Yoga module will be implemented in Stage 3")
    elif choice == "3":
        print("\n[WATER CONSUMPTION]")
        print("Hydration module will be implemented in Stage 3")
    elif choice == "4":
        print("\n[MATCH PERFORMANCE]")
        print("Match module will be implemented in Stage 4")
    elif choice == "5":
        print("\n[WEEKLY ANALYSIS]")
        print("Weekly analytics will be implemented in Stage 3")
    elif choice == "6":
        print("\n[MONTHLY ANALYSIS]")
        print("Monthly analytics will be implemented in Stage 3")
    elif choice == "7":
        display_information()
    elif choice == "0":
        print("\nClosing MYTIC...")
        running = False
    else:
        print("\nInvalid Selection!")
        print("Please enter a valid menu option")


# ===========================================================
# 5. APPLICATION INFORMATION
# ===========================================================
def display_information():
    """
    Display general information about MYTIC
    """
    print("\nAPPLICATION INFORMATION")
    print("-" * 55)

    print(f"Application: {APP_NAME}")
    print(f"Version: {APP_VERSION}")
    print(f"Description: {APP_DESCRIPTION}")

    print(f"\nUser: {user_name}")
    print(f"Position: {user_position}")

    print("\nWeekly Training Schedule:")
    print("Tuesday - Saturday")
    print("Sunday: Official Match Day")
    print("Monday: Complete Rest Day")

    print("\nDaily Activities:")
    print("One football session per training day.")
    print("One mini yoga/stretching session daily.")
    print("Daily water consumption tracking.")
    print("-" * 55)



# ===========================================================
# 6. MAIN APPLICATION FUNCTION
# ===========================================================
def main():
    """
    Main function responsible for running MYTIC
    Controls the application lifecycle and menu loop
    """
    global running
    display_header()

    while running:
        display_menu()

        # Receive user input
        choice = input("Enter your choice: ").strip()

        # Process the selected operation
        process_choice(choice)

    print("\nThank you for using MYTIC!")
    print("Keep training. Keep improving.")



# ===========================================================
# 7. APPLICATION ENTRY POINT
# ===========================================================
if __name__ == "__main__":
    main()















