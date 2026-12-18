# Task 2: Names and marks of 10 students stored in lists

names = ["Aarav", "Riya", "Kabir", "Ananya", "Vihaan",
         "Isha", "Rohan", "Meera", "Aditya", "Sneha"]
marks = [78, 92, 65, 88, 54, 73, 95, 41, 69, 83]

# Topper and lowest scorer
highest = max(marks)
lowest = min(marks)
topper = names[marks.index(highest)]
lowest_scorer = names[marks.index(lowest)]

# Class average
average = sum(marks) / len(marks)

# Count students who scored above average (using a loop)
above_average = 0
for m in marks:
    if m > average:
        above_average += 1

print("Name       Marks")
print("-" * 16)
for i in range(len(names)):
    print(f"{names[i]:<10} {marks[i]}")

print("-" * 16)
print(f"Topper         : {topper} ({highest} marks)")
print(f"Lowest scorer  : {lowest_scorer} ({lowest} marks)")
print(f"Class average  : {average:.2f}")
print(f"Above average  : {above_average} students")
