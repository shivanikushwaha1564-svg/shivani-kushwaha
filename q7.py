#program by : shivani kushwaha
#Roll no : 63
#list assignment:7
#Ask a user for a fruit name. Check if it exists in your fruit_basket list using the in keyword.
fruits = ["apple","banana","mango","orange"]

fruit = input("Enter fruit name: ")

if fruit in fruits:
    print("Fruit exists")
else:
    print("Fruit not found")