with open("hello1.txt","r") as f1:
    data=f1.readlines()
for i in data:
    if i[0] in "aeiouAEIOU":
        print(i)
