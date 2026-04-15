with open("input.txt","r") as f2:
    data=f2.readlines()
print(len(data))
words=[]
for i in data:
    temp=i.split()
    words.extend(temp)
print(len(words))
count=0
for i in words:
    count+=len(i)
print(count)