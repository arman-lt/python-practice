# a) Input & Variables

name = input("Enter student name: ")

math = float(input("Enter Math grade: "))
physics = float(input("Enter Physics grade: "))
python = float(input("Enter Python grade: "))


# b) Calculations

average = (math + physics + python) / 3
average_rounded = round(average, 2)

gpa = average / 25

if average >= 90:
    scholarship = 35000
else:
    scholarship = 0


# c) Formatted Output

print("\n==============================")
print("      STUDENT REPORT CARD")
print("==============================")

print(f"\nStudent : {name}")
print(f"Math    : {math}")
print(f"Physics : {physics}")
print(f"Python  : {python}")

print("------------------------------")
print(f"Average : {average_rounded}")
print(f"GPA     : {gpa}")
print(f"Scholarship : {scholarship} KZT")

print("==============================")

# d) Comparison

print(f"\nScholarship granted: {average >= 90}")
print(f"Perfect score: {average == 100}")