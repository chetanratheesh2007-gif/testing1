with open("hello.txt","r") as f1:
    data=f1.read().split()
a=input()
print(data.count(a))
