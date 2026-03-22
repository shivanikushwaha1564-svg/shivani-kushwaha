#Create a list of ages. Create two new lists: minors (under 18) and adults (18 and above)
ages = [12,18,25,10,30,15]

minors = []
adults = []

for i in ages:
    if i < 18:
        minors.append(i)
    else:
        adults.append(i)

print("Minors:",minors)
print("Adults:",adults)