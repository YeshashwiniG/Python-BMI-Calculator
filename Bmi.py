weight=float(input("Enter your weight in Kg: "))
height=float(input("Enter height in cm: "))
bmi=weight/((height/100)**2)
print(f"BMI is {bmi:.2f} kg/m2")
if bmi<=18.5:
    print("Underweight")
elif bmi<=24.9:
    print("Healthy Weight")
elif bmi>=25.0 and bmi<=29.9:
    print("Overweight")
else:
    print("Obese")