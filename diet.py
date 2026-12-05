# Member 3: Dietary suggestions
# Use fictional information for practice.


def get_number(message, minimum, maximum):
    # Ask until the user enters a valid number.
    while True:
        try:
            number = float(input(message))

            if minimum <= number <= maximum:
                return number

            print("Enter a number from", minimum, "to", maximum)

        except ValueError:
            print("Please enter a number.")


def get_yes_no(message):
    # Accept only yes or no.
    while True:
        answer = input(message).strip().lower()

        if answer in ["yes", "no"]:
            return answer

        print("Please enter yes or no.")


def calculate_bmi(weight, height):
    # Convert height to metres and calculate BMI.
    height_metres = height / 100
    return weight / (height_metres ** 2)


def get_category(bmi):
    # Return the adult BMI category.
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Healthy weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obesity"


def show_suggestions(category, vegetarian, special_diet):
    # Display general food ideas using the questionnaire answers.
    print("\nFOOD SUGGESTIONS")
    print("These are educational examples, not a medical diet.")

    if special_diet == "yes":
        print("This example cannot plan meals for special dietary needs.")
        print("Ask a qualified dietitian for an individual plan.")
        return

    if category == "Underweight":
        print("Discuss your nutrition needs with a clinician.")
    elif category == "Healthy weight":
        print("Include a variety of foods in balanced meals.")
    else:
        print("Discuss your BMI before changing calorie intake.")

    if vegetarian == "yes":
        foods = [
            "Lentils",
            "Chickpeas",
            "Vegetables",
            "Whole-grain khubz"
        ]
    else:
        foods = [
            "Grilled chicken",
            "Lentils",
            "Vegetables",
            "Whole-grain khubz"
        ]

    for food in foods:
        print("-", food)


def main():
    # Run this member's part independently for practice.
    print("HEALTHY LIFE — MEMBER 3")
    print("Use fictional adult information only.")

    adult = get_yes_no(
        "Is the fictional person aged 20 or older? (yes/no): "
    )

    if adult == "no":
        print("This example uses adult BMI categories only.")
        return

    profile = {}

    profile["weight"] = get_number(
        "Weight in kg: ", 25, 350
    )

    profile["height"] = get_number(
        "Height in cm: ", 100, 250
    )

    profile["vegetarian"] = get_yes_no(
        "Vegetarian? (yes/no): "
    )

    profile["special_diet"] = get_yes_no(
        "Pregnancy, breastfeeding, allergies, eating disorder, "
        "or medical dietary needs? (yes/no): "
    )

    bmi = calculate_bmi(
        profile["weight"],
        profile["height"]
    )

    category = get_category(bmi)

    print(f"\nBMI: {bmi:.2f}")
    print("Category:", category)
    print("BMI is a screening measure, not a diagnosis.")

    show_suggestions(
        category,
        profile["vegetarian"],
        profile["special_diet"]
    )


if __name__ == "__main__":
    main()