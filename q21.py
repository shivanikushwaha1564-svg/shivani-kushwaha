#program by : shivani kushwaha
#Roll no : 63
#list assignment:21
#"A teacher stores marks of students in a listmarks = [78, 65, 89, 90, 56] write a program to:Print all marks Find total marks Find average marks Find highest marks Find lowest marks"
marks = [78,65,89,90,56]

print("All marks:",marks)

print("Total marks:",sum(marks))

avg = sum(marks)/len(marks)
print("Average marks:",avg)

print("Highest marks:",max(marks))

print("Lowest marks:",min(marks))