with open("blank.txt","r") as f:
    data=f.readlines()
for i in data:
    if i=="\n":
        data.remove(i)
print(data)
with open("clean.txt","w") as f:
    f.writelines(data)