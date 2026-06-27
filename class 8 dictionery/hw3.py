scores = [78, 92, 65, 88, 74]

# Task 1
print(scores[1])
print(scores[-1])

# Task 2
total=0

for score in scores:
    total = total + score

print(total)

# Task 3
count=0

for score in scores:
    if score >= 80:
        count = count + 1

print(count)