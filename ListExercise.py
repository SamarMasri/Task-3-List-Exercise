fruits=["Apple","Banan","Cherry","Melon","Grapes"]

print("Fruits list:",fruits)

print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])


fruits[1] = "Mango"
print("After changing 2nd item:", fruits)

fruits.insert(2, "Watermelon")
print("After adding Watermelon:", fruits)


fruit_name = input("Enter a fruit name: ")
if fruit_name in fruits:
    print("In the list")
else:
    print("Not in the list.")


fruits.sort()
print("Sorted list:", fruits)