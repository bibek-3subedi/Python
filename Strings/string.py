print("Gracias")
print("All is well")

name = "Bibek"
print(name)


# Multiline Strings 
# Method 1 : using three double quotes
statement = """ The more you hesitate, 
the harder it gets."""

print(statement)

# Method 2 : using three single quotes 
statement = ''' The more you hesitate, 
the harder it gets.'''

print(statement)


#Strings are arrays 

a = "Thank you"
print(a[1])

#Looping through a string
for x in "notebook":
    print(x)

for x in "elephant":
    print(x)

# String length

name = "Bibek Subedi"
print(len(name))


# Check String 
text = " Life is too good to be true"
print("true" in text)
print("game" in text)

text = " Life is too good to be true"
if "good" in text:
    print("yeah, 'good' is present")
if "happy" not in text:
    print("No, 'happy' is not present")

#format 
print("Mohammad has {} apples".format(27))

animal = "dog"
action = "bite"
print("Does your {} {} ?".format(animal,action))

ram_string = "Ram loves {} and {}"
print(ram_string.format("Mathematics", "Psychology"))