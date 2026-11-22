months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
print(months[0]) #January
print(months[10]) #October
#print(months[35]) index error

list = [1,4.0,'Max',True]
print(list[0])
print(list[len(list)-1])
print(list[-1])

w3 = months[6:9]
print(w3)

first_half = months[:6]
print(first_half)

second_half = months[6:]
print(second_half)

print(len(months))

greeting = "Good day"
print(len(greeting))

#when using slicing , the lower index is inclusive and upper index is exclusive.
list_of_random_things = [1, 3.4, 'a string', True]
print(list_of_random_things[1:2])


print("Sunday" not in months)
print("Monday" in months)

