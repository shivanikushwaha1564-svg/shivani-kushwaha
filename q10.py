#program by : shivani kushwaha
#Roll no : 63
#list assignment:10
#Given a list of 10 student marks, count how many students scored above 40.
marks = [35,45,60,20,50,70,39,80,41,55]

count = 0

for i in marks:
    if i > 40:
        count +=1

print("Students above 40:",count)