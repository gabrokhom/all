#creating list
my_list=['blanket','pillow','hat','phone']
print(my_list)
#accses elements
print(my_list[3])
#adding elements
my_list.append('charger')
print(my_list)
#adding where i want(spesifik position)
my_list.insert(2,'dress')
print(my_list)
#Removing stuff from the list
my_list.remove('hat')
print(my_list)
#pop is to remove a item using index number
my_list.pop(2)
print(my_list)
#update elements
my_list[1]='my_dog'
print(my_list)
#length of the list
print(len(my_list))
#loop thrue a list
for item in my_list:
    print(item)
#chek element
if 'pillow' in my_list:
    print('it is in')
else:
    print('you are sleeping on youre dog!')
# soorting the list
my_list.sort()
print(my_list)
# revers list
my_list.reverse()
print(my_list)
#taking a part of list
slice1=my_list[0:2]
print(slice1)
#negetive indexing
slice2=my_list[-3:-1]
print(slice2)

