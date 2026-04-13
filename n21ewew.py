fruit = ["apple", "banana", "cherry", "guava", "kiwi", "mango", "orange", "papaya", "peach", "pear", "pineapple", "plum", "strawberry", "watermelon"]

print("Length of the list is", len(fruit))
print("The first item in the list is", fruit[0])
print("The last item in the list is", fruit[-1])

fruit.append("lemon")
print("The updated list is", fruit)

fruit.remove("guava")
print("The updated list is", fruit)

fruit.sort()
print("The sorted list is", fruit)

fruit.pop(1)
print("The updated list is", fruit)

fruit.reverse()
print("The reversed list is", fruit)

print("Multiplication of list", fruit*2)

fruit = fruit[:4]

print("The sliced list is", fruit)

fruit.clear()
print("The updated list is", fruit)