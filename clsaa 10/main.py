#creating a tuplis
fruits=('appel','banana','mango','pear')
print(fruits)
#acsessing value
print(fruits[1])
# #tuplis are safe
# fruits.append('coconut')
# print(fruits)
# #reaplacing does also not work
# fruits[1]='nut'
# print(fruits)
#adding
newfruits=fruits+('coconut',)
print(newfruits)
#remoeving item
temp=list(fruits)
temp.remove('banana')
fruits=tuple(temp)
print(fruits)
#joining of 2 tupils
ty=(1,2,3)
ty2=(4,5,6)
ty3=ty+ty2
print(ty3)
#reapinting tupils
color=('red','blue')
print(color*3)
#counting items
numbers=(1,2,3,4,5,6,7,8,9,5,5)
print(numbers.count(5))
#finding items position
print(numbers.index(9))
#packing putting values in 
student=('gabriel',15,'grade two','vwo')
#tupile unpacking
name,age,grade,clas=student
print(clas)
