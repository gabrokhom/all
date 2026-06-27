# 🎯 3. Count Vowels in a Word

# Write a function that:

# Takes a word as input
# Counts how many vowels are in it using a loop
# def Vowlcounter():

#     count=0
#     word=input('give me the word of wich i will determean how many vowls it has ').lower()
#     for letter in word:
#         if letter=='a' or letter=='e' or letter=='i' or letter=='o' or letter=='u':
#             count+=1

#     print('you have',count,'vowls')

        
# Vowlcounter()

# while True:
#     answer=input('do you want to see a new word? pls type yes or no ').lower()
#     if answer=='yes':
#         Vowlcounter()
#     elif answer=='no':
#         print('thanks for visiting me')
#         break
#     else:
#         answer=input('type yes or no ')
#         if answer=='yes':
#             Vowlcounter()
#         elif answer=='no':
#             print('thanks for visiting me')
#             break
#         else:
#             print('you just had to type yes OR no')
#             break

        
# Password Strength Checker
#  Ask the user to enter a password

# Check using a function:
# Length should be at least 6
# Should contain a number
# Print "Strong" or "Weak"  


# password=input('type a pasword and i will say if it is stong ')      
# has_number=False
# for ch in password:
#     if ch.isdigit():
#         has_number=True
# if len(password)>=6 and has_number:
#     print('youre password is safe ')
# else:
#     print('the password you have is not very safe ')

def Pas_chek():
    
    password=input('type a pasword and i will say if it is stong ')      
    has_number=False
    for ch in password:
        if ch.isdigit():
            has_number=True
    if len(password)>=6 and has_number:
        print('youre password is safe ')
    else:
        print('the password you have is not very safe ')


