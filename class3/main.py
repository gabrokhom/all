# Write a Python program that prints 5 stars in a row using a for loop.
# Expected Output:

# *****

# for i in range(5):
#     print('*',end='')




# Write a Python program that prints only the even numbers from 1 to 20 using a for loop.

# for i in range(2,21,2):
#     print(i)




# Write a Python program that prints a number pyramid like this:

# Output:

# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5

# for i in range(1,6):
#     for g in range(1,i+1):
#         print(g,end=' ')
#     print()

# for i in range(3):
#     for h in range(4):
#         print('*',end=' ')

#     print()

# for i in range(2):
#     for j in range(3):
#         print(j, end=" ")
#     print()

# Write a Python program using nested for loops to print this pattern:

# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5

# for i in range(6):
#     for a in range(i):
#         print(i,end=' ')
#     print()

# Write a Python program using nested for loops to print this pattern:

# 1 2 3 4 5
# 1 2 3 4
# 1 2 3
# 1 2
# 1


# for i in range(6):
#     for a in range(i):
#         print(a,end=' ')
#     print()



# Break steatment
# Stops the loop early
# for i in range(5):
#     if i==3:
#         break
#     print(i)

# continiue statment
# skips one turn of the loop
# for i in range(5):
#     if i==2:
#         continue
#     print(i)