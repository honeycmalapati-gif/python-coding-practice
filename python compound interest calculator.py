# python compound interest calculator

principal = 0
rate = 0
time = 0

while True:
    principal = float(input("Enter the principle amount:"))
    if principal < 0:
        print("Principle cant be less than or equal to zero")
    else:
        break

while True:
    rate = float(input("Enter the interest rate:"))
    if rate < 0:
        print("rate cant be less than or equal to zero")
    else:
        break
while True:
    time = float(input("Enter the time in years:"))
    if time < 0:
        print("time cant be less than or equal to zero")
    else:
        break

final_amount = principal * (1 + rate/100) ** time
print(f"Balance after {time} year/s: ${final_amount:.2f}")