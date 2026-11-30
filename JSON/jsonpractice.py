'''JSON is a syntax for storing and exchanging data.
JSON is text, written with JavaScript object notation. '''

#Parse JSON : COnvert from JSON to Python
#We can parse JSON string by using the json.loads() method.
# the result will be a python dictionary.

# COnvert from JSON to Python

import json
x = '{"name":"Bibek","age":20,"city":"Kathmandu"}'
y = json.loads(x) #parse x
print(y["city"]) #the result is a Python dictionary.


#Convert from Python to JSON
#How? 
#Simply using json.dumps() method

import json
x = {"Name":"Bibek",  #Dictionary
     "age":20,
     "city":"Kathmandu"}

y = json.dumps(x) #converts into json
print(y)  #the result is a json string

#Convert Python objects into JSON strings, and print the values

import json

print(json.dumps({"name": "John", "age": 30}))
print(json.dumps(["apple", "bananas"]))
print(json.dumps(("apple", "bananas")))
print(json.dumps("hello"))
print(json.dumps(42))
print(json.dumps(31.76))
print(json.dumps(True))
print(json.dumps(False))
print(json.dumps(None))



#Order the result
import json

x = {
  "name": "John",
  "age": 30,
  "married": True,
  "divorced": False,
  "children": ("Ann","Billy"),
  "pets": None,
  "cars": [
    {"model": "BMW 230", "mpg": 27.5},
    {"model": "Ford Edge", "mpg": 24.1}
  ]
}

# sort the result alphabetically by keys:
print(json.dumps(x, indent=4, sort_keys=True))


'''Instructions
Inside the editor, complete the following steps:
Import the json module
Create a variable x with this JSON string: '{"name": "Emil", "age": 30}'
Convert the JSON string into a Python dictionary and store it in y
Print the age from y'''


import json
x = '{"name":"Emil","age":30}'
y = json.loads(x)
print(y["age"])


