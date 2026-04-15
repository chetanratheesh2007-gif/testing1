import csv
with open("test1.csv","w") as fi:
    data=csv.writer(fi)
    data.writerow(["id","name","age"])
    data.writerows([1,"chetan",19],[2,"kevin",18])
