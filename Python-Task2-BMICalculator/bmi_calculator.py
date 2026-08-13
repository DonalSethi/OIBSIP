print("================================")
print("       BMI CALCULATOR")
print("================================")

while True:
    try:
        weight = float(input("Enter your weight in kg: "))

        if weight <= 0:
            print("❌ Weight must be a positive number.")
            continue

        height = float(input("Enter your height in meters: "))

        if height <= 0:
            print("❌ Height must be a positive number.")
            continue

        bmi = weight / (height ** 2)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        print("\n--------------------------------")
        print(f"Your BMI is: {bmi:.2f}")
        print(f"Category: {category}")
        print("--------------------------------")

        break

    except ValueError:
        print("❌ Please enter numbers only.")