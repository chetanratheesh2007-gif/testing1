dict={}
n=input().lower()
for i in n:
    if i in dict:
        dict[i]+=1
    else:
        dict[i]=1
print(dict)