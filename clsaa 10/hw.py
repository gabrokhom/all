scores=(85,92,78,95,88,76,90)
count=0
for score in scores:
    if score>= 90:
        count+= 1
highet = max(scores)
print("Students with 90 or above:",count)
print("Highest score:",highet)