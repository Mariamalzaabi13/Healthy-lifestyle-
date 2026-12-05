# Calculate BMI
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi


# Classify BMI
def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


# Ask health questions
def health_questionnaire():
    print("\nHealth Questionnaire")

    activity = input("What is your activity level (Low/Moderate/High)? ")
    diet = input("What are your eating habits (Healthy/Unhealthy)? ")
    goal = input("What is your health goal (Lose/Maintain/Gain weight)? ")

    answers = {
        "activity": activity,
        "diet": diet,
        "goal": goal
    }

    return answers


# Get and validate weight and height
def get_measurements():
    while True:
        try:
            weight = float(input("Enter your weight in kg: "))

            if weight > 0 and weight <= 500:
                break

            print("Invalid weight. Try again.")

        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:
            height = float(input("Enter your height in meters: "))

            if height >= 0.5 and height <= 2.5:
                break

            print("Invalid height. Try again.")

        except ValueError:
            print("Please enter a valid number.")

    return weight, height


# Complete BMI assessment
def bmi_assessment():
    print("\nBMI Assessment")

    weight, height = get_measurements()
    bmi = calculate_bmi(weight, height)
    category = classify_bmi(bmi)
    bmi = round(bmi, 2)

    print("Your BMI:", bmi)
    print("BMI Category:", category)

    answers = health_questionnaire()

    results = {
        "weight": weight,
        "height": height,
        "bmi": bmi,
        "category": category,
        "questionnaire": answers
    }

    return results

# Connect BMI assessment to the main menu
def run_bmi_menu():
    return bmi_assessment()
    
if __name__ == "__main__":
    print(bmi_assessment())
