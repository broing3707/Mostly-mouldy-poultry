from sympy import *
from numpy import random
rand = random.randint(0,100)
while True:
    print(rand)
    print("try to guess a number from 1-100")
    guess1 = int(input("select your first guess"))
    if guess1 == rand:
        print("correct!!!!")
        break
    elif guess1 < rand:
        print("too low")
    else:
        print("too high")
    guess2 = int(input("select your second guess"))
    if guess2 == rand:
        print("correct!!!!")
        break
    elif guess2 < rand:
        print("too low")
    else:
        print("too high")
    guess3 = int(input("select your third guess"))
    if guess3 == rand:
        print("correct!!!!")
        break
    elif guess3 < rand:
        print("too low")
    else:
        print("too high")
    guess4 = int(input("select your fourth guess"))
    if guess4 == rand:
        print("correct!!!!")
        break
    elif guess4 < rand:
        print("too low")
    else:
        print("too high")
    guess5 = int(input("select your fifth guess"))
    if guess5 == rand:
        print("correct!!!!")
        break
    elif guess3 < rand:
        print("too low")
        print("you lose")
        break
    else:
        print("too high")
        print("you lose")
        break
