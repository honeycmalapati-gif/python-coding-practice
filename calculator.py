#calculator
def get_number():
    while True:
        A = input("enter a number: ")
        try:
            A = float(A)
            return A
        except:
            print("Invalid input")

A = get_number()
B = get_number()

operator = input("Enter the operator (+ - * / % **): ")

if operator == "+":
    result = A+B
    print(result)
elif operator == "-":
    result = A-B
    print(result)
elif operator == "*":
    result = A*B
    print(result)
elif operator == "/":
    if B == 0:
        print("Cannot divide by zero")
    else:
        result = A/B
        print(result)
elif operator == "%":
    if B == 0:
            print("Cannot divide by zero")
    else:
        result = A%B
        print(result)
elif operator == "**":
    result = A**B
    print(result)
else:
    print("Invalid input")



