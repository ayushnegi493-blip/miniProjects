Order=[]
print("Welcome to cLack Restaurant")
while True:
    print("---Menu---")
    print("Order Food")
    print("View Bill")
    print("Total Collection")
    print("Exit")

    choice=int(input("Enter your choice"))
    if(choice==1):
        Pizza=int(input("Enter pizza price"))
        Burger=int(input("Enter burger price"))
        Pasta= int(input("Enter pasta price"))
        Coke=int(input("Enter coke price"))
    

        order={
            "Pizza": Pizza,
            "Burger": Burger,
            "Pasta": Pasta,
            "Coke": Coke

        }

        Order.append(order)
        print("Items added sucessfully")

    elif(choice==2):
        if(len(Order)==0):
            print("Please Order Some Food")
        else:
            print("Food Added")
            count=1
            for eachkey in Order:
                print(f"Menu->{count},{eachkey['Pizza']},{eachkey['Burger']},{eachkey['Pasta']},{eachkey['Coke']}")
                count=count+1

    elif(choice==3):
        if(len(Order)==0):
            print("Please Order Some Food")
        else:
            total=0
            for eachkey in Order:
                bill=eachkey["Pizza"]+eachkey["Burger"]+eachkey["Pasta"]+eachkey["Coke"]
                total=total+bill
            print("Total Collection",total)

    elif(choice==4):
        print("Thanks for using it")
        break
    else:
        print("Please enter right choice") 

 