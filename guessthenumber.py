import random
number=random.randint(1,100)
def intro():
    global name
    name=input("please provide your namee")
    print("welcome to the guess the number game",name,"im going to generate a game 1 to 100 and you need to guess it")
    if number%2==0:
        print("hint-its an even number")
    else:
        print("its an odd number")
    print("Go ahead!! start guessing ")
def game():
    count=0
    try:
      while count <6:
        guess=int(input("enter your guess"))
        if guess<1 or guess>100:
            print("the number should be in the range of 1 to 100!!!!!")
        else:
           count=count+1
           if guess <number:
              print("the entered value is too low")
           elif  guess>number:
              print("the netered valye is too high")
           elif guess==number:
              break
      if guess==number:
         print("good job you guessed it in",count,"attempts")
      else:
         print("the correct number was",number)
    except:
       print("please enter a proper number")
restart="yes"
while restart=="yes":
   intro()
   game()
   restart=input("do you want to play again")    
