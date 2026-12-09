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
