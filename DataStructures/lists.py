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

my_list = [1, 2, 3, 4, 5]
my_list[0] = 'one'
print(my_list)

#practice questions
month = 8
days_in_month = [31,28,31,30,31,30,31,31,30,31,30,31]

# use list indexing to determine the number of days in month

num_days = (days_in_month[month -1])

print(num_days)

#practicequestion2

eclipse_dates = ['June 21, 2001', 'December 4, 2002', 'November 23, 2003',
                 'March 29, 2006', 'August 1, 2008', 'July 22, 2009',
                 'July 11, 2010', 'November 13, 2012', 'March 20, 2015',
                 'March 9, 2016']
                 
                 
# TODO: Modify this line so it prints the last three elements of the list
print(eclipse_dates[-3:])