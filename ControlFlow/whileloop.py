#While Loop
i = 1
while i < 6:
  print(i)
  i += 1
else:
  print("i is no longer less than 6")

card_deck = [4, 11, 8, 5, 13, 2, 8, 10]
hand = []

while sum(hand) < 17:
  hand.append(card_deck.pop())


start_num = 1
end_num = 10
count_by = 3


break_num = start_num
while break_num <= end_num:
    break_num += count_by
    
print(break_num)

#Practice Question
'''Write a while loop that finds the largest square number less than an integerlimit and stores it in a variable nearest_square. A square number is the product of an integer multiplied by itself, for example 36 is a square number because it equals 6*6.

For example, if limit is 40, your code should set the nearest_square to 36.'''
limit = 40
num = 0
nearest_square = 1

while (num+1) * (num+1) < limit :
    num = num + 1
    nearest_square = num * num
result = nearest_square
print(result)


num_list = [422, 136, 524, 85, 96, 719, 85, 92, 10, 17, 312, 542, 87, 23, 86, 191, 116, 35, 173, 45, 149, 59, 84, 69, 113, 166]

count_odd = 0
list_sum = 0
i = 0
len_num_list = len(num_list)

while (count_odd < 5) and (i < len_num_list): 
    if num_list[i] % 2 != 0:
        list_sum += num_list[i]
        count_odd += 1
    i += 1

print ("The numbers of odd numbers added are: {}".format(count_odd))
print ("The sum of the odd numbers added is: {}".format(list_sum))