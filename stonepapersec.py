import random

ans=["rock","paper","scissors"] 
comp_choice= random.randint(0,2)
while True:
    user_choice=int(input("Enter 0 for stone,1 for scissors and 2 for paper"))




    if user_choice<0 or user_choice>2:
        print("Invalid")
    elif user_choice==0 and comp_choice==1:
         print("you win")
    elif user_choice==0 and comp_choice==2:
        print("computer win")
    elif user_choice==1 and comp_choice==0:
        print("computer win")
    elif user_choice==1 and comp_choice==2:
        print("you win")
    elif user_choice==2 and comp_choice==0:
     print("you win")
    elif user_choice==2 and comp_choice==1:
     print("computer win")
    elif user_choice== comp_choice:
        print("game over")
    again=input("play again? (y/n)")
    if again=="n":
       print('Thanks for playing')
       break
    
       





