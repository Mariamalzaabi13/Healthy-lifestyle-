"""Main console menu Healthy Life App (HIM 2213 Final Project)."""

# Try import modules from profile, bmi, diet, calories, reminders modules. If import fail, set function as None.
try:
    from profiles import run_profile_menu
except ImportError:
    run_profile_menu = None

try:
    from bmi import run_bmi_menu
except ImportError:
    run_bmi_menu = None

try:
    from diet import run_diet_menu
except ImportError:
    run_diet_menu = None

try:
    from calories import run_calorie_menu
except ImportError:
    run_calorie_menu = None

try:
    from reminders import run_reminder_menu
except ImportError:
    run_reminder_menu = None


# Define function get_menu_choice(min_option=1, max_option=6). Ask user to input menu choice from min_option to max_option. Check if user input is within bounds. If yes, return choice. Else print error message and repeat loop. If exception occurs, print error message.
def get_menu_choice(min_option=1, max_option=6):
    """Prompt the user for a valid integer menu option and return it."""
    while True:
        raw_choice = input(f"Select an option ({min_option}-{max_option}): ").strip()
        try:
            choice = int(raw_choice)
            if min_option <= choice <= max_option:
                return choice
            print(f"Please enter a number between {min_option} and {max_option}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


# Define function display_main_menu(user_name, water_ml, water_goal_ml). Print main menu along with user name and current water intake versus goal.
def display_main_menu(user_name, water_ml, water_goal_ml):
    """Print the main menu and current daily hydration summary."""
    print("\n==========================================")
    print("         HEALTHY LIFE CONSOLE APP         ")
    print("==========================================")
    print(f"Active User: {user_name} | Water: {water_ml}/{water_goal_ml} ml")
    print("1. Account Profile (profiles.py)")
    print("2. BMI & Questionnaire (bmi.py)")
    print("3. Dietary Recommendations (diet.py)")
    print("4. Calorie Calculator (calories.py)")
    print("5. Water & Medicine Reminders (reminders.py)")
    print("6. Exit")


# Define main function. Set default variables. Start infinite loop to display main menu and accept choice. Based on choice run corresponding function from imported module. If not imported, display error message.
def main():
    """Run the main application loop for the team's console app."""
    # Sample/fictional details only (never use real patient or personal data)
    active_user = "Sample User"
    daily_water_goal_ml = 2500
    water_consumed_ml = 0

    while True:
        display_main_menu(active_user, water_consumed_ml, daily_water_goal_ml)
        choice = get_menu_choice(1, 6)

        if choice == 1:
            if callable(run_profile_menu):
                updated_name = run_profile_menu()
                if updated_name:
                    active_user = str(updated_name).strip()
            else:
                print("\n[profiles.py] Not committed yet.")

        elif choice == 2:
            if callable(run_bmi_menu):
                run_bmi_menu()
            else:
                print("\n[bmi.py] Not committed yet.")

        elif choice == 3:
            if callable(run_diet_menu):
                run_diet_menu()
            else:
                print("\n[diet.py] Not committed yet.")

        elif choice == 4:
            if callable(run_calorie_menu):
                run_calorie_menu()
            else:
                print("\n[calories.py] Not committed yet.")

        elif choice == 5:
            if callable(run_reminder_menu):
                water_consumed_ml = run_reminder_menu(
                    water_ml=water_consumed_ml,
                    goal_ml=daily_water_goal_ml,
                )
            else:
                print("\n[reminders.py] Not committed yet.")

        elif choice == 6:
            print("\nThank you for using the Healthy Life App. Goodbye!")
            break


# Run main function if ran from current script.
if __name__ == "__main__":
    main()
