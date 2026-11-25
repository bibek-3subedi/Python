#for loop
cities = ["Kathmandu","Pokhara","Chitwan","Mustang"]
for city in cities:
    print(city)

#Using the range() Function with for Loops
#range(start=0, stop, step=1) first and third argument is optional
for i in range(0,5,3):
    print(i)

for i in range(3):
    print("hello")

for i in range(3):
    print(i)

#Creating a new list
cities = ["Kathmandu","Lalitpur","Bhaktapur"]
maincity = []

for city in cities:
    maincity.append(city) #.append(city.titles()) for first letter capital each

print(cities)
print(maincity) 

cities = ["Kathmandu","Lalitpur","Bhaktapur"]
for index in range(len(cities)):
    cities[index]=cities[index].title() 

sentence = ["the", "quick", "brown", "fox", "jumped", "over", "the", "lazy", "dog"]

for word in sentence:
    print(word)

for i in range(5, 31, 5):
    print(i)


'''
Write a for loop that iterates over the names list to create a usernames list. To create a username for each name, make everything lowercase and replace spaces with underscores. Running your for loop over the list:

names = ["Joey Tribbiani", "Monica Geller", "Chandler Bing", "Phoebe Buffay"]

should create the list:

usernames = ["joey_tribbiani", "monica_geller", "chandler_bing", "phoebe_buffay"]
Use the .replace()(opens in a new tab) method to replace the spaces with underscores.
'''

names = ["Joey Tribbiani", "Monica Geller", "Chandler Bing", "Phoebe Buffay"]
usernames = []

for name in names:
    usernames.append(name.lower().replace(" ","_"))

print(usernames)


#Practice Questions

'''Write a for loop that uses range() to iterate over the positions in usernames to modify the list. Like you did in the previous quiz, change each name to be lowercase and replace spaces with underscores. After running your loop, this list
usernames = ["Joey Tribbiani", "Monica Geller", "Chandler Bing", "Phoebe Buffay"]
should change to this:
usernames = ["joey_tribbiani", "monica_geller", "chandler_bing", "phoebe_buffay"]'''

usernames = ["Joey Tribbiani", "Monica Geller", "Chandler Bing", "Phoebe Buffay"]

for i in range(len(usernames)):
    usernames[i]=usernames[i].lower().replace(" ","_")
print(usernames)


#Practice Question
'''Write a for loop that iterates over a list of strings, tokens, and counts how many of them are XML tags(opens in a new tab). XML is a data language similar to HTML. You can tell if a string is an XML tag if it begins with a left angle bracket "<" and ends with a right angle bracket ">". Keep track of the number of tags using the variable count.
You can assume that the list of strings will not contain empty strings.'''

tokens = ['<greeting>', 'Hello World!', '</greeting>']
count = 0

for i in tokens:
    if(i[0]=="<" and i[-1] == ">"):
        count = count + 1
print(count)


