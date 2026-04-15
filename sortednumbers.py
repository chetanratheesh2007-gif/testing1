a=set(input().split())
b=set(input().split())
c=list(a.union(b))
c.sort()
for i in c:
    print(i,end=" ")
    