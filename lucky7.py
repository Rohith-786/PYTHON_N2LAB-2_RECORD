import random 
import time 
score=100
turns=0
while score>0:
    dice1=random.randint(1,6)
    dice2=random.randint(1,6)
    total=dice1+dice2
    print("Sum is :",total)
    if total==7:
        score+=7
    else:
        score-=7
    turns+=1
    print("Your score:",score)
    print("-"*20)
    time.sleep(3)
print("Game Over!!")
print("The total number of turns are:",turns)
    