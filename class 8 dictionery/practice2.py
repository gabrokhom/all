# Create a dictionary where:

# Key = student name
# Value = number of days present

# Example:

# attendance = {
#     "Riya": 20,
#     "Aman": 18,
#     "Neha": 22
# }
# 🕹️ Tasks:
# Print all student names
# Print attendance of a particular student
# Find the student with the highest attendance
# Add a new student to the dictionary
# Update attendance of an existing student

# attendance = {
#     "Riya": 20,
#     "Aman": 18,
#     "Neha": 22
# }

# #1
# print(attendance.keys())

# #2
# name=input('choose the student ')
# print(attendance[name])

# #3
# highest=0
# name1=''
# for t in attendance:
#     if attendance[t]>highest:
#         highest=attendance[t]
#         name1=t
# print(t,':',highest)

# #4
# attendance['john']=24
# print(attendance)

# #5
# attendance['Aman']='26'
# print(attendance)

numbers_list=[1,3,2,4,11,13]
#1
print(numbers_list[0])
print(numbers_list[-1])

#2
count=0
for numbers in numbers_list:
    if numbers%2==0:
        count=count+1


print(count)

        


