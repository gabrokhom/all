

number=int(input("Enter a number: "))

sum_odd=0
i = 1

while i <= number:
    sum_odd=sum_odd + i
    i = i + 2

print("Sum of odd numbers:", sum_odd)