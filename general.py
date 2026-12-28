
rows = int(input("enter the no of rows:"))
columns = int(input("enter the no of columns:"))
symbols = input("enter the symbol to use:")

for i in range(rows):
    for x in range(columns):
        print(" ", i+1)
        print(symbols, end =" ")
    print()