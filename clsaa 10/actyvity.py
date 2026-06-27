# Write a program to:

# Find and print the largest treasure value.
# Count how many treasures are worth 100 or more.
# Calculate the total value of all treasures.
# Print only the treasures worth less than 100.

treasures = (50, 120, 75, 200, 90, 150)
largesttreasure=treasures[0]
for i in treasures:
    if i>largesttreasure:
        largesttreasure=i
print(f'largest treasure is {largesttreasure}')

for i in treasures:
    if i>=100:
        print(i)

t1,t2,t3,t4,t5,t6=treasures
print(t1+t2+t3+t4+t5+t6)

lesstreasure=treasures[0]
for i in treasures:
    if i<lesstreasure:
        lesstreasure=i
print(f'smalles treasure is {lesstreasure}')