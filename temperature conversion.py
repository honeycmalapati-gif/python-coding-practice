# temperature conversion

temp = float(input("enter the temperature:"))
unit = input(" is the unit farenhit or celcius (F or C):")

if unit == "F":
    temp = (temp - 32) *5/9
    unit = "Cel"
    print(f" the temp is {temp} {unit}")
elif unit =="C":
    temp = (temp * 1.8) +32
    unit = "Fah"
    print(f" the temp is {temp} {unit}")
else:
    print(f"{unit} is invalid")

# to type ° in windows we have to use alt+0176, in mac use shift+Option+8