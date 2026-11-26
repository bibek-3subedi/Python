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


#Practice Question
'''Write some code, including a for loop, that iterates over a list of strings and creates a single string, html_str, 
which is an HTML list. For example, if the list is items = ['first string', 'second string'], printing html_str should output:

<ul>
<li>first string</li>
<li>second string</li>
</ul>
That is, the string's first line should be the opening tag <ul>. 
Following that is one line per element in the source list, surrounded by <li> and </li> tags.
 The final line of the string should be the closing tag </ul>.'''

items = ['first string', 'second string']
html_str = "<ul>\n"  

for i in items:
    html_str += "<li>" + i + "</li>\n"
html_str += "</ul>"
print(html_str)


#Building Dictionaries

#Method 1: Using a for loop to create a set of counters
book_title =  ['great', 'expectations','the', 'adventures', 'of', 'sherlock','holmes','the','great','gasby','hamlet','adventures','of','huckleberry','fin']
word_counter = {}
for word in book_title:
    if word not in word_counter:
        word_counter[word] = 1 
    else: 
        word_counter[word] += 1

print(word_counter)

#Method 2: Using the get method
book_title =  ['great', 'expectations','the', 'adventures', 'of', 'sherlock','holmes','the','great','gasby','hamlet','adventures','of','huckleberry','fin']
word_counter = {}

for word in book_title:
    word_counter[word] = word_counter.get(word,0)+1

print(word_counter)


cast = {
           "Jerry Seinfeld": "Jerry Seinfeld",
           "Julia Louis-Dreyfus": "Elaine Benes",
           "Jason Alexander": "George Costanza",
           "Michael Richards": "Cosmo Kramer"
       }

print("Iterating through keys:")
for key in cast:
    print(key)

print("\nIterating through keys and values:")

for key,value in cast.items():
    print("Actor :{}   Role :{}".format(key,value))

#Pracitce question
# You would like to count the number of fruits in your basket. 
# In order to do this, you have the following dictionary and list of
# fruits.  Use the dictionary and list to count the total number
# of fruits, but you do not want to count the other items in your basket.

result = 0
basket_items = {'apples': 4, 'oranges': 19, 'kites': 3, 'sandwiches': 8}
fruits = ['apples', 'oranges', 'pears', 'peaches', 'grapes', 'bananas']

#Iterate through the dictionary

#if the key is in the list of fruits, add the value (number of fruits) to result

for stuff,count in basket_items.items():
    for fruit in fruits:
        if fruit == stuff:
            result = count + result
print(result)

# Practice Question
# You would like to count the number of fruits in your basket. 
# In order to do this, you have the following dictionary and list of
# fruits.  Use the dictionary and list to count the total number
# of fruits and not_fruits.

fruit_count, not_fruit_count = 0, 0
basket_items = {'apples': 4, 'oranges': 19, 'kites': 3, 'sandwiches': 8}
fruits = ['apples', 'oranges', 'pears', 'peaches', 'grapes', 'bananas']

#Iterate through the dictionary

#if the key is in the list of fruits, add to fruit_count.

#if the key is not in the list, then add to the not_fruit_count
for stuffs,count in basket_items.items():
    if stuffs in fruits :
        fruit_count = fruit_count + count
    else:
        not_fruit_count = not_fruit_count + count

print(fruit_count, not_fruit_count)



num_list = [422, 136, 524, 85, 96, 719, 85, 92, 10, 17, 312, 542, 87, 23, 86, 191, 116, 35, 173, 45, 149, 59, 84, 69, 113, 166]
count = 0
sum = 0
for num in num_list:
    if( num % 2 != 0 and count <5):
        sum += num
        count = count + 1
print(sum)