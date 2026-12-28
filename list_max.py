numbers = [12, 7, 25, 3, 18]
largest = numbers[0]
for n in numbers:
    if n > largest:
        largest = n
    else:
        continue    
print("The largest number is:", largest)