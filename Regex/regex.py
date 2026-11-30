# Python RegEX

#A RegEx, or Regular Expression, is a sequence of characters that forms a search pattern.

#RegEx can be used to check if a string contains the specified search pattern.


import re

#Check if the string starts with "Thor" and ends with "Force":

txt = "Thor inherit the Odin Force"
x = re.search("^Thor.*Force$",txt)

if x:
  print("YES! We have a match!")
else:
  print("No match")


'''RegEx Functions
Function:Description
findall	:Returns a list containing all matches
search:	Returns a Match object if there is a match anywhere in the string
split	:Returns a list where the string has been split at each match
sub	:Replaces one or many matches with a string'''

#findall() function
import re

#Return a list containing every occurrence of "ai":

txt = "The rain in Spain"
x = re.findall("ai", txt)
print(x)

x = re.findall("ov", txt)
print(x)
#return an empty list if no match was found.

#Search for the first white space character in the string
txt = "The rain in Spain"
x = re.search("\s", txt)

print("The first white-space character is located in position:", x.start()) 


#Split() Function

x = re.split("\s", txt)
print(x)

#control the number of occurrences by specifying the maxsplit parameter
x = re.split("\s",txt,1)
print(x)



#sub() function
#Replaces the matches with the text of your choice
x = re.sub("\s","Replaced",txt)
print(x)

#Here "\s" is used so what's the use?
#\s matches any single whitespace character—such as a space ( ), tab (\t), or newline (\n)




#We can control the number of replacements by specifying the count parameter
# #Replace the first two occurrences of a white-space character with the digit 9:
txt = "The rain in Spain"
x = re.sub("\s", "9", txt, 2)
print(x)

x= re.sub("\s","9",txt,3)
print(x)


#Match Object
# It is an object containing information about the search and the result.
# no any match , None will be returned.

import re

#The search() function returns a Match object:
txt = "The rain in Spain"
x = re.search("ai", txt)
print(x)

#Output: <re.Match object; span=(5, 7), match='ai'>

'''Match Object Properties:
.span() returns a tuple containing the start-, and end positions of the match.
.string returns the string passed into the function
.group() returns the part of the string where there was a match
'''


'''Instructions
Inside the editor, complete the following steps:
Import the re module
Create a variable txt with the value "The rain in Spain"
Search for "Spain" in txt and store the result in x
Print the position (span) of the match'''


import re
txt = "The rain in Spain"
x = re.search("Spain",txt)
print(x.span())
