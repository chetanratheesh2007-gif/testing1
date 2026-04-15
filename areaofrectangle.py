def area(a,b=None):
    if b==None:
        return a*a
    return a*b
lst=input("enter value").split()
lst=list(map(int,lst))
if len(lst)==1:
    print(area(lst[0]))
else:
    print(area(lst[0],lst[1]))