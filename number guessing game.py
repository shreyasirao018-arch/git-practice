#number guessing game
import random
a=int(input("starting number: "))
b=int(input("ending number: "))
secret = random.randint(a,b)
t=0

while t<7:
        try:
             guess=int(input("Guess the number!: "))
        except ValueError:
             print("enter a valid number")
             continue
        t=t+1
        if (guess<a or guess>b):
            print("number out of range")
        else:    
            if guess<secret:
                print("too low")
            elif guess>secret:
                print("too high")
            else:
                print("correct!")
                print("the number of tries it took",t)
                break
else:
    print("game ended, the number was",secret)


         
