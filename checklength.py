import csv
with open("data.csv","r") as f:
    data=list(csv.reader(f))
print(len(data)-1)