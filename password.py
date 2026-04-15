for i in range(0,3):
    a=input("Enter Your Password = ")
    if a=="secret":
        print("Welcome")
        break
    else:
        if i==2:
            print("Locked out")
        else:
            print("Try again")
