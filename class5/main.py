# Create a program where:

# You define a function report_card(name, marks)
# The function should:
# Print the student’s name
# Calculate and print the grade based on marks:
# 90 and above → Grade A
# 75–89 → Grade B
# 50–74 → Grade C
# 30-49 → Grade D
#  0-29 → Grade F


# def report_card(name, marks):
#     print("Student Name:", name)

#     if marks >= 90:
#         grade = "A"
#     elif marks >= 75:
#         grade = "B"
#     elif marks >= 50:
#         grade = "C"
#     elif marks >= 30:
#         grade = "D"
#     else:
#         grade = "F"

#     print("Marks:", marks)
#     print("Grade:", grade)


# # Example usage
# student_name = input("Enter student name: ")
# student_marks = int(input("Enter marks: "))

# report_card(student_name, student_marks)




# Write a function to:

# Take a number as input
# Check whether it is a prime number or not
# Print the result

# def prime_number_taker():
#     num=int(input('give me a number and i will say if it is a prime number or not (: '))
#     if num<2:
#         print('this is not a prime number')
#     else:
#         isprime=True
#         for i in range(2,num):
#             if num%i==0:
#                 isprime=False
#         if isprime:
#             print('prime number')
#         else:
#             print('not a prime number')

# prime_number_taker()

# def add(a, b):
#     return a + b

# result = add(2, 3)
# print(result)

def mult(num1,num2):
    return num1*num2


answer=mult(5,90)
print(answer)

                
    

