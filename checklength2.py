import csv
with open("data.csv","r") as f:
    data=(csv.DictReader(f))
    for i in data:
        print(i)