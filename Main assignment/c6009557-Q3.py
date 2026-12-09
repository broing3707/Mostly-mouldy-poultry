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
    else print("too high")
