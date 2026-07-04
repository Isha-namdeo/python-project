import random
def play_game():
    secret=random.randint(1,50)
    attempts=3
    score=0
    print("Welcome to the Game")
    print("you have only 3 chances")

    for i in range(attempts):
     guess=int(input("Guess a Number"))
     if guess==secret:
      print("correct Guessing!")
      score=attempts-i

     elif guess < secret:
      print("Too low")

     elif guess > secret :
      print("Too high!")
 
    else :
     print("Game Over")
     print("your Score",score)
# again concept
while True:
   play_game()
   again=input(("Do you Want to play again?(Yes/No)")).lower()
   if again!="yes":
      print("Thanks for Playing")
      break