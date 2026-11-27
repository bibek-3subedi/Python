# try:
#     num = int(input("Enter the number"))
#     print(num)
# except:
#     print("That's not a valid number")


# try:
#     num = int(input("Enter a number:"))
# except ValueError:
#     print("Invalid Input")
# else: 
#     print("half is:",num/2)
# finally:
#     print("Attempt successful, bruhda")


def party_planner(cookies, people):
    leftovers = None
    num_each = None
    
    try :
        num_each = cookies // people
        leftovers = cookies % people
    except ZeroDivisionError as e:
        print("Invalid Input, shouldn't be zero:",e)

    return(num_each, leftovers)

lets_party = 'y'
while lets_party == 'y':

    cookies = int(input("How many cookies are you baking? "))
    people = int(input("How many people are attending? "))

    cookies_each, leftovers = party_planner(cookies, people)

    if cookies_each:  
        message = "\nLet's party! We'll have {} people attending, they'll each get to eat {} cookies, and we'll have {} left over."
        print(message.format(people, cookies_each, leftovers))

    lets_party = input("\nWould you like to party more? (y or n) ")


