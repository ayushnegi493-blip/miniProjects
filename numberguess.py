import random

number=random.randint(1,100)

while True:
    choice=int(input("Guess the number between 1 and 100:"))
    if choice<1 or choice>100:
        print("Invalid!Please try Again")
    elif choice<number:
         print("Too Low")
    elif choice==number:
        print("congo! you guess the right number 🥳")
        break
    else:
        print("too high")
   

