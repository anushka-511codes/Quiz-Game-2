print("====Guessing Game====")
print(" (Guess a number between 1 to 100)")
import random
number= random.randint(1,100)
Attempt=0
while True:
    guess=int(input("enter your guess: "))
    Attempt+=1
    if guess<number:
        print("your guess is too much low")
    elif guess>number:
        print("your guess is too much high")
    else:
        print("correct guess!")
        break
    
print("congratulations! you guessed the number correctly,You took",Attempt,"attempts to guess the number")