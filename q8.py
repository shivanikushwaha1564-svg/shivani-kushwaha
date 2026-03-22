#program by : shivani kushwaha
#Roll no : 63
#list assignment:8
#Given a list of numbers 1-20, create a new list that contains only the even numbers.
numbers = list(range(1,21))

even = []

for i in numbers:
    if i%2==0:
        even.append(i)

print(even)