import csv
with open("data.csv","r") as f:
    data=list(csv.reader(f))
for i in data:
    print(i)
    