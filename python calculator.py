# python calculator

operator = input("enter an operator( + - * /):")
num1 = float(input("enter the first number:"))
num2 = float(input("enter the second number:"))

if operator == "+":
    result = num1+num2
    print(round(result, 2))
elif operator == "-":
    result = num1-num2
    print(round(result,2))
elif operator == "*":
    result = num1*num2
    print(round(result,2))
elif operator == "/":
    result = num1/num2
    print(round(result,2))
else :
    print("invalid input")