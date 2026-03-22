#program by : shivani kushwaha
#Roll no : 63
#list assignment:9
#Write a program that takes a list of names and a "search_name" from the user. Print the index where the name is found, or "Not Found."
names = ["Rahul","Aman","Neha","Priya"]

search = input("Enter name: ")

if search in names:
    print("Index:",names.index(search))
else:
    print("Not found")