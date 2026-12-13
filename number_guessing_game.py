import random

level = input("Enter your level: ")

if level == "easy":
    lives = 10
elif level == "medium":
    lives = 5
else:
    lives = 3

computer = random.randint(1,101)
#print("computer's guess: ",computer)

while True:
    print("Lives: ",lives)
    user = int(input("Enter the  guess:  "))
               
               
    if user == computer:
               print("User won.")
               print("lives left: ",lives)
               break
    elif user > computer:
        print("Too high.")
        lives = lives - 1
        
    else:
        print("Too low.")
        lives = lives - 1
      
    if lives == 0:
        print("You loose! ha ha ha")
        break
        

       
    