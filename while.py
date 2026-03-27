candies = 10

for i in range(candies):
    print("giving a candy to a friend!")

    if candies - (i + 1) == 5:
        print("only 5 candies left. stopping distribution.")
        break
