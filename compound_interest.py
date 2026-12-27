P = float(input("Enter the principal amount: "))
r = float(input("Enter the annual interest rate : "))
n = int(input("Enter the number of times that interest is compounded per year: "))
A = P * (1 + r) ** n
print(f"{A:.2f}")