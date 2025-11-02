#4. create a calculator that takes two numbers and an operator (+, -, *, /) and performs the operation. Handle division by zero and invalid input errors.

try:
    num1=float(input("Enter first number:"))
    num2=float(input("Enter second number:"))
    operator=input("Enter operator (+,-,*./):")

    if operator=="+":
        result=num1+num2
        print("Sum=",result)

    elif operator=="-":
        result=num1-num2
        print("Difference=",result)

    elif operator=="*":
        result=num1*num2
        print("Product=",result)

    elif operator=="/":
        if num2==0:
            print("Error: Division by zero is invalid")
        else:
            result=num1/num2
            print("Division=",result)

    else:
        print("Invalid operator")

except ValueError:
    print("Enter valid number")