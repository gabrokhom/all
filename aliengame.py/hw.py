codes=[12,7,25,18,31,42,9]

count=0
for code in codes:
    if code>20:
        count+=1

largest=codes[0]
for code in codes:
    if code>largest:
        largest=code

even=[]
for code in codes:
    if code%2==0:
        even.append(code)

odd_sum=0
for code in codes:
    if code%2!=0:
        odd_sum+=code

print(count)
print(largest)
print(even)
print(odd_sum)

if largest>40:
    print("Access Granted")
else:
    print("Access Denied")