x =float(input("what is x? "))
y =float(input("what is y? "))
z =float(input("what is z? "))
largest = x
if largest < y:
    largest = y
if largest < z:
    largest = z
print(f"The largest number is {largest}")