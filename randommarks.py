import random

marks = []
for i in range(20):
    marks.append(random.randint(0, 100))

low = []
mid = []
high = []

for m in marks:
    if m <= 30:
        low.append(m)
    elif 31 <= m <= 69:
        mid.append(m)
    else:
        high.append(m)

print("All Marks:", marks)
print("Marks <= 30:", low)
print("Marks 31 to 69:", mid)
print("Marks >= 70:", high)
