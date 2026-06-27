def check_number(n):
    if n % 2==0:
        return "even"
    else:
        return "odd"

number = int(input("Enter a number: "))
result = check_number(number)
print(result)