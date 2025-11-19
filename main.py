fruits = ["Mango", "Banana", "Orange", "Apple", "Kiwi"]

print("The length of the list is : ", len(fruits))
print("The length of the list is : ", fruits[0])
print("The length of the list is:", fruits[-3])

fruits.append("Coconut")
print(fruits)

fruits.remove("Kiwi")
print(fruits)

fruits.sort()
print(fruits)

fruits.pop(2)
print(fruits)

fruits.reverse()
print(fruits)

print("Multiplication of the list:" , fruits*2)

sliced = fruits[1:4]
print(sliced)

sliced.clear()
print("clear function of the list:" , sliced)