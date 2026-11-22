a = "Hello, People!"
print(a.lower()) #Lower case

print(a.strip()) # remove whitespace

print(a.replace("H","K")) # replace string

#splits the string into substrings if it finds instances of the separator
print(a.split(","))
 
a = "Hello"
b = "People"
c = a + b
print(c)

#fstrings : combine strings and numbers
roll = 45
print(f"My name is Bibek, I am {roll}")