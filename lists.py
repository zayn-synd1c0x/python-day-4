numbers = []

count = int(input("How many numbers? "))

for i in range(count):
    n = float(input("Enter a number: "))
    numbers.append(n)

total = sum(numbers)
average = total / len(numbers)

print("Numbers:", numbers)
print("Total:", total)
print("Average:", average)

coords = (numbers[0], numbers[-1])
print("First and last as tuple:", coords)