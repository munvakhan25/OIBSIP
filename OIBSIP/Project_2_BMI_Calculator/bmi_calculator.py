def calculate_bmi(weight, height):
    return weight / (height * height)
def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


print("=== ADVANCED BMI CALCULATOR ===")

try:
    weight = float(input("Enter weight (kg): "))
    height = float(input("Enter height (meters): "))

    if weight <= 0 or height <= 0:
        print("Weight and height must be positive values.")
    else:
        bmi = calculate_bmi(weight, height)
        category = bmi_category(bmi)

        print("\nBMI Result")
        print("BMI:", round(bmi, 2))
        print("Category:", category)

except ValueError:
    print("Invalid input. Please enter numeric values.")
