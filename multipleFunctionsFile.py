class multipleFunctions():
    def oddEven():
        num=int(input("Enter a value : "))
        if(num%2==0):
            print("Given number is Even")
            message="Even Number"
        else:
            print("Given number is Odd")
            message="Odd Number"
        return message

    def BMI():
        bmi=round(float(input("Enter the BMI Index : ")),2)
        if bmi<18.5:
            print("Underweight")
            message="Underweight"
        elif 18.5 <= bmi < 25.0:
            print("Normal weight")
            message="Normal weight"
        elif 25.0 <= bmi < 30.0:
            print("Overweight")
            message="Overweight"
        else:
            print("Obese")
            message="Obese"
        return message