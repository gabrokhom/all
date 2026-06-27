
# Alien Signal Locator 👽
# Goal: Find the hidden alien signal on a 6×6 space radar.

# Gameplay:

# Grid represents space
# Alien signal is randomly placed
# Player enters coordinates
# Hints: “Signal stronger north-east”
# import random

# for i in range(6):
#     for j in range(6):
#         print('* ',end='')
#     print()

# apR=random.randint(0,6)
# apC=random.randint(0,6)

# stop=0


# def rowguesser():
#     global stop
#     guessR=int(input('wich r do you think it is ? '))
#     if guessR<apR:
#         print('it is more R')

#     elif guessR>apR:
#         print('it is less R')

#     elif guessR==apR:
#         print('you did the R')
#         stop=stop+1

#     else:
#         print('wrong number')

# def collemguesser():
#     global stop
#     guessC=int(input('wich c do you think it is ? '))
#     if guessC<apC:
#         print('it is more C')

#     elif guessC>apC:
#         print('it is less C')

#     elif guessC==apC:
#         print('you did the C')
#         stop=stop+1
        

#     else:
#         print('wrong number')

# while True:
#     rowguesser()
#     collemguesser()
#     if stop==2:
#         print('you found the alien signal👽👽👽')
#         break


import random

apR = random.randint(0, 5)
apC = random.randint(0, 5)

while True:

    print("\nSPACE RADAR")
    for i in range(6):          # Outer loop = rows
        for j in range(6):      # Inner loop = columns
            print("*", end=" ")
        print()

    guessR = int(input("Which row do you think it is (0-5)? "))
    guessC = int(input("Which column do you think it is (0-5)? "))

    if guessR == apR and guessC == apC:
        print("You found the alien signal 👽👽👽")
        break

    hint = ""

    if guessR < apR:
        hint += "South "
    elif guessR > apR:
        hint += "North "

    if guessC < apC:
        hint += "East"
    elif guessC > apC:
        hint += "West"

    print("Signal stronger:", hint)

