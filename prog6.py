count = 0

print("Numbers divisible by 9 between 20 and 80:")

for num in range(20, 81):
    if num % 9 == 0:
        print(num)
        count = count + 1

print("Total count:", count)