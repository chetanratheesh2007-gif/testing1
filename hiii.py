#accept a int from the user handle the error if the user enters a string instead of a number
a=input("enter a number")
try:
    a=int(a)
    print("you entered a number")
except ValueError:
    print("you entered a string instead of a number")