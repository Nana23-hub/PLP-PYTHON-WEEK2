##create an empty list
my_list = []
##append the following element
my_list.append(10)
print(my_list)
my_list.append(20)
print(my_list)
my_list.append(30)
print(my_list)
my_list.append(40)
print(my_list)
my_list.append(50)
print(my_list)

##insert
my_list.insert(1, 15)
print(my_list)
## extend
my_list.extend([50,60,70])
print(my_list)
##Remove
my_list.remove(70)
print(my_list)
##Sort
my_list.sort()
print(my_list)
##Print the index of value 30
print(my_list.index(30))