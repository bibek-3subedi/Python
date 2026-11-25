''' Equals: a == b
Not Equals: a != b
Less than: a < b
Less than or equal to: a <= b
Greater than: a > b
Greater than or equal to: a >= b
'''

a = 33
b = 45
if b > a:
     print("b is greater than a")

semester = 5 #int(input("Enter which semester you are in:\n"))
if semester == 5:
     print("Go to 4th floor")
elif semester == 3:
    print("Go to first floor")
elif semester == 7:
     print("go to 6th floor")
else:
     print("GO to reception")

#Practices

phone_balance = 100
bank_balance = 5000

if phone_balance < 90:
    phone_balance += 10
    bank_balance -= 10

print(phone_balance)
print(bank_balance)



number = 145
if number % 2 == 0:
    print("Number " + str(number) + " is even.")
else:
    print("Number " + str(number) + " is odd.")

age = 35

free_up_to_age = 4
child_up_to_age = 18
senior_from_age = 65


concession_ticket = 25
adult_ticket = 20

if age <= free_up_to_age:
    ticket_price = 0
elif age <= child_up_to_age:
    ticket_price = concession_ticket
elif age >= senior_from_age:
    ticket_price = concession_ticket
else:
    ticket_price = adult_ticket

message = "Somebody who is {} years old will pay NRS {} to ride the bus.".format(age, ticket_price)
print(message)

# Practice 
points = 174  

if points >= 1 and points <= 50:
    result = "Congratulations! You won a wooden rabbit!"
elif points >= 51 and points <= 150:
    result = "Oh dear, no prize this time."
elif points >= 151 and points <= 180:
    result = "Congratulations! You won a wafer-thin mint!"
elif points >= 181 and points <= 200:
    result = "Congratulations! You won a penguin!"
else:
    result = "Oh dear, no prize this time."

print(result)

#Practice
answer = 45
guess = 67

if guess < answer:
    result = "Oops!  Your guess was too low."
elif guess > answer:
    result = "Oops!  Your guess was too high."
elif guess == answer:
    result = "Nice!  Your guess matched the answer!"

print(result)

'''
# Depending on where an individual is from we need to tax them 
# appropriately.  The states of CA, MN, and 
# NY have taxes of 7.5%, 9.5%, and 8.9% respectively.
# Use this information to take the amount of a purchase and 
# the corresponding state to assure that they are taxed by the right
# amount.
'''

state = "NY"
purchase_amount = 10000

if state == "CA":
    tax_amount = .075
    total_cost = purchase_amount*(1+tax_amount)
    result = "Since you're from {}, your total cost is {}.".format(state, total_cost)

elif state == "MN":
    tax_amount = .095
    total_cost = purchase_amount*(1+tax_amount)
    result = "Since you're from {}, your total cost is {}.".format(state, total_cost)

elif state == "NY":
    tax_amount = .089
    total_cost = purchase_amount*(1+tax_amount)
    result = "Since you're from {}, your total cost is {}.".format(state, total_cost)

print(result)

#Boolean Expressions for conditions
weight = 55
height =1.64
if 18.5 <= weight / height**2 < 25:
    print("BMI is considered 'normal'")


its_raining = True
its_sunny = True
if its_raining == True and its_sunny == True:
    print("Can you see the rainbow")


is_cold = True
if is_cold:
    print("The weather is cold!")


#errors as it's 0 , it's considered false and if error more than 0 , it's considered true.
errors = 1
if errors:
    print("You have {} errors to fix!".format(errors))
else:
    print("No errors to fix!")


#Practice Questions
points = 174  # use this as input for your submission

# establish the default prize value to None

prize = None
# use the points value to assign prizes to the correct prize names
prizes = ["wooden rabbit",None,"wafer-thin mint","penguin"]


# use the truth value of prize to assign result to the correct prize

if (points <= 50):
    prize = prizes[0]
elif (points <= 150):
    prize =prizes[1]
elif (points <= 180):
    prize =prizes[2]
else:
    prize = prizes[3]
    
if prize:
    result = "Congratulations! You won a {}!".format(prize)
else:
    result = "Oh dear, no prize this time."
print(result)
