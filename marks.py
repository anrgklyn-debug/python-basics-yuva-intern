# Program 3: Total, percentage and grade for 5 subjects
subjects = 5
total = 0

for i in range(1, subjects + 1):
    marks = float(input(f"Enter marks for subject {i} (out of 100): "))
    total = total + marks

percentage = total / (subjects * 100) * 100

if percentage >= 80:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 50:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "Fail"

print("Total      :", total, "/", subjects * 100)
print("Percentage :", round(percentage, 2), "%")
print("Grade      :", grade)
