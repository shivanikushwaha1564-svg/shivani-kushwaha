#program by : shivani kushwaha
#Roll no : 63
#list assignment:11
#Take a list like [-5, 3, -2, 8]. Create a new list where all negative numbers are converted to positive.
nums = [5,-3,2,-8]

new = []

for i in nums:
    new.append(abs(i))

print(new)