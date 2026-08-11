# BMI Calculator
# Take height (meters) and weight (kg).

h = float(input("Enter your height in meters: "))
w = float(input("Enter your weight in kilograms: "))


bmi = w / (h ** 2)

print(f"Your BMI is: {bmi}")