#program by : shivani kushwaha
#Roll no : 63
#list assignment:15
#A week's temperatures are stored in a list. Find how many days were "Hot" (above 35°C)
temps = [32,36,40,28,37,30,38]

count = 0

for t in temps:
    if t > 35:
        count +=1

print("Hot days:",count)