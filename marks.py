marks = []
count = int(input("How many marks do you want to enter? "))

for i in range(count):
    val = int(input("Enter mark: "))
    marks.append(val)
print("All marks:", marks)
print("Highest mark:", max(marks))
print("Lowest mark:", min(marks))
avg = sum(marks) / len(marks)
print("Average mark:", avg)
above_50 = 0
for m in marks:
    if m > 50:
        above_50 = above_50 + 1

print("Count of marks above 50:", above_50)

