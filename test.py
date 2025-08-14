import random

num = random.randint(1, 10)
while True:
    yournum = input("Please a number between 1~10, " \
                    "I'll tell you when you're right: ")
    if int(yournum) == num:
        print("You got it!")
        break
    elif int(yournum) > num:
        print("It's bigger!")
    else:
        print("It's smaller")