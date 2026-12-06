import csv

CALORIES_FILE = "calories_log.csv"

ACTIVITY_FACTORS = {
    "1": ("Sedentary (little or no exercise)", 1.2),
    "2": ("Lightly active (light exercise 1-3 days/week)", 1.375),
    "3": ("Moderately active (moderate exercise 3-5 days/week)", 1.55),
    "4": ("Very active (hard exercise 6-7 days/week)", 1.725),
}


def calculate_bmr(gender, weight_kg, height_cm, age_years):
    """Calculate BMR."""
    base = (10 * weight_kg) + (6.25 * height_cm) - (5 * age_years)
    if gender.strip().lower() == "m":
        return round(base + 5, 1)
    return round(base - 161, 1)


def calculate_daily_calories(bmr, activity_key, bmi_category=""):
    """Find maintenance calorie level and recommended level based on user’s BMI category."""
    _, factor = ACTIVITY_FACTORS.get(activity_key, ("Sedentary", 1.2))
    maintenance = round(bmr * factor)

    category_clean = bmi_category.strip().lower()
    if "underweight" in category_clean:
        suggested = maintenance + 300
        goal_note = "Gentle surplus (+300 kcal) for healthy weight gain"
    elif "overweight" in category_clean or "obese" in category_clean:
        suggested = max(1200, maintenance - 400)
        goal_note = "Moderate deficit (-400 kcal) for gradual weight management"
    else:
        suggested = maintenance
        goal_note = "Maintenance calories for weight stability"

    return maintenance, suggested, goal_note


def save_calorie_record(record, filename=CALORIES_FILE):
    """Write calorie calculation record to a CSV file."""
    file_exists = False
    try:
        with open(filename, mode="r", encoding="utf-8"):
            file_exists = True
    except FileNotFoundError:
        file_exists = False

    with open(filename, mode="a", newline="", encoding="utf-8") as f:
        fieldnames = [
            "label",
            "bmi_category",
            "bmr",
            "maintenance_kcal",
            "suggested_kcal",
            "goal_note",
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(record)


def load_calorie_records(filename=CALORIES_FILE):
    """Read saved calorie calculation records from CSV."""
    records = []
    try:
        with open(filename, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                records.append(row)
    except FileNotFoundError:
        pass
    return records


def display_saved_records(records):
    """Print calorie records from user’s profile."""
    if not records:
        print("\nNo saved calorie records yet.")
        return

    print("\n--- Saved Calorie Records ---")
    for idx, rec in enumerate(records, start=1):
        print(
            f"{idx}. {rec['label']} | BMI: {rec['bmi_category']} | "
            f"Target: {rec['suggested_kcal']} kcal/day ({rec['goal_note']})"
        )


def run_calorie_menu():
    """Build calorie calculator menu in the terminal."""
    records = load_calorie_records()

    while True:
        print("\n=== Calorie Calculator Menu ===")
        print("1. Calculate daily calories")
        print("2. View saved calorie records")
        print("3. Back to main menu")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            try:
                label = input("Enter a sample profile label (no real personal data): ").strip()
                if not label:
                    label = "Sample Entry"

                gender = input("Enter gender for BMR formula (M/F): ").strip().lower()
                if gender not in ("m", "f"):
                    print("Please enter M or F.")
                    continue

                age = int(input("Enter age in years: ").strip())
                weight_kg = float(input("Enter weight in kg: ").strip())
                height_cm = float(input("Enter height in cm: ").strip())

                if age <= 0 or weight_kg <= 0 or height_cm <= 0:
                    print("Age, weight, and height must be positive numbers.")
                    continue

                bmi_category = input(
                    "Enter BMI category from step 2 (e.g., Normal, Underweight, Overweight): "
                ).strip()

                print("\nSelect activity level:")
                for key, (desc, _) in ACTIVITY_FACTORS.items():
                    print(f"{key}. {desc}")
                activity_key = input("Activity choice (1-4): ").strip()
                if activity_key not in ACTIVITY_FACTORS:
                    print("Invalid activity choice.")
                    continue

                bmr = calculate_bmr(gender, weight_kg, height_cm, age)
                maintenance, suggested, goal_note = calculate_daily_calories(
                    bmr, activity_key, bmi_category
                )

                print(f"\nEstimated BMR: {bmr} kcal/day")
                print(f"Maintenance Calories: {maintenance} kcal/day")
                print(f"Suggested Daily Target: {suggested} kcal/day ({goal_note})")

                record = {
                    "label": label,
                    "bmi_category": bmi_category or "Not specified",
                    "bmr": bmr,
                    "maintenance_kcal": maintenance,
                    "suggested_kcal": suggested,
                    "goal_note": goal_note,
                }
                save_calorie_record(record)
                records.append(record)
                print("Saved calculation to CSV.")

            except ValueError:
                print("Invalid number entered. Please try again.")

        elif choice == "2":
            display_saved_records(records)

        elif choice == "3":
            return

        else:
            print("Please select an option between 1 and 3.")
