# Part2- 20minutes
# 1.Create a program that stores marks of 5 students in a list.
# Tasks:
# Print the highest mark
# Print the lowest mark
# Calculate and print the average marks
# Print how many students scored above 75
# Example:
# marks = [78, 45, 90, 67, 82]

marks=[78, 45, 90, 67, 82]

highest=0
for mark in marks:
    if mark > highest:
        highest=mark

print(highest)

lowest=marks[0]

for mark in marks:
    if mark < lowest:
        lowest=mark

print(lowest)

total=0

for mark in marks:
    total= total+mark

avrege=total/len(marks)

print(avrege)

num_students=0

for mark in marks:
    if num_students > 75:
        num_students=num_students+1

print(num_students)
    


# 2.Inventory Management System
# Create an inventory management system using dictionaries and functions.
# Initial Data:
# inventory = {
#    "pen": 20,
#    "notebook": 15,
#    "eraser": 10
# }
# Tasks:
# Create functions for:
# Add a new product
# Update stock quantity
# Sell a product
# Display all products and quantities
# Find products with stock less than 5
# Rules:
# Selling should reduce stock
# Do not allow stock to become negative
# If a product does not exist, show an error message
# Allow adding completely new products to the inventory

inventory = {
   "pen": 20,
   "notebook": 15,
   "eraser": 10
}

def add(name, stock):
    inventory[name]=stock

add('pin',15)


    

