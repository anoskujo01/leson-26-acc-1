import random 
import time
number=random.randint(1,100)
def intro():
    print("may i ask you for your name?")
    global name
    name=input()
    print(name+",we are going to play a game. t am thinking of a number between 1 and 100")
    if(number%2==0):
        x='even'
    else:
        x='odd'
    print("\nthis is an {} number".format(x))
    time.sleep(0.5)
    print("go ahead. guess!!")
def pick():
    guesstaken=0
    while guesstaken <5:
        time.sleep(0.25)
        enter=input("guess")
        try:
            guess=int(enter)
            if guess<=100 and guess >1:
                guesstaken=(guesstaken+1)
                if guesstaken <6:
                    if guess<number:
                        print("the guess of the number that you have entered is too low")
                    if guess>number:
                        print("the guess of the number that you have entered is too high")
                    if guess!=number:
                        time.sleep(0.5)
                        print("try again")
                    if guess==number:
                        break
            if guess>100 or guess <1:
                print("silly goose!that number isn't in the range!")
                time.sleep(0.25)
                print("please enter a number between 1 and 100")
        except:
            print("i dont think that "+enter+"is a number.sorry")
    if guess==number:
        guesstaken=str(guesstaken)
        print("good job,{}! you have guessed the number in {} guesses!".format(name,guesstaken
                )               
            )
    if guess!=number:
        print("nope. the number i was thinking of was"+str(number))
playagain="yes"
while playagain=="yes or playagain"=="y" or playagain=="yes":
    intro()
    pick()
    print("do you want to play again")
    playagain=input()