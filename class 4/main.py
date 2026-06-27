import random
# Write a program using a while loop to print numbers from 1 to 10.

# x=1
# while x<11:
#     print('x=',x)
#     x=x+1

# Print numbers from 10 to 1 using a while loop.


# x=10
# while x>0:
#     print('x=',x)
#     x=x-1

# 👉 Ask the user to enter a password.
# Keep asking until they enter "python123".
# Print "Access Granted!" when correct.

# password = ""

# while password != "python123":
#     password = input("Enter the password: ")

# print("Access Granted!")


# 🎯 Activity 6: Even Numbers Finder

# 👉 Print all even numbers from 1 to 20 using a while loop.

# x=0

# while x<21:
#     print(x)
#     x=x+2


# Print numbers from 1 to 10, but skip number 5 using continue.


# x = 1

# while x <= 10:
#     if x == 5:
#         x += 1
#         continue
#     print(x)
#     x += 1



# Create a program where:

# The computer sets a secret number (e.g., 7)
# The user keeps guessing the number
# Count how many attempts the user takes
# If the guess is wrong, print:
# "Too high" or "Too low"
# When the user guesses correctly:
# Print "Correct!"


num=random.randint(1,100)
guess=''

while num!=guess:
    guess=int(input('enter the number'))
    if guess<num:
        print('to low')
    elif guess>num:
        print('to high')
    elif guess==num:
        print('you guessd it!')
    else:
        print('not valid number')