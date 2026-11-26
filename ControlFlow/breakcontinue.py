#Break terminates a loop
#Continue skips one iteration of the loop


headlines = ["Local Bear Eaten by Man",
             "Legislature Announces New Laws",
             "Peasant Discovers Violence Inherent in System",
             "Cat Rescues Fireman Stuck in Tree",
             "Brave Knight Runs Away",
             "Papperbok Review: Totally Triffic"]
news_ticker = ""
for line in headlines:
    news_ticker += line + " "
    if len(news_ticker) >= 140:
        news_ticker = news_ticker[:140]
        break

print(news_ticker)

#Practice Question
## Your code should check if each number in the list is a prime number
check_prime = [26, 39, 51, 53, 57, 79, 85]
for num in check_prime:
    for i in range(2,num):
        if num % i == 0:
            print("{} is NOT a prime number, because {} is a factor of {}".format(num,i,num))
            break
    else:
            print("{} is a prime number".format(num))

            