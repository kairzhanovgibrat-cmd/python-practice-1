# Dana, 95, 88, 92
# a
name = input("Enter student name: ")
math = float(input("Enter Math grade: "))
physics = float(input("Enter Physics grade: "))
python = float(input("Enter Python grade: "))

# b
average = (math + physics + python) / 3
scholarship = 35000 if average >= 90 else 0
gpa = average / 25

# c
print("=" * 30)
print("STUDENT REPORT CARD")
print("=" * 30)
print(f"Student : {name}")
print(f"Math : {math}")
print(f"Physics : {physics}")
print(f"Python : {python}")
print("-" * 30)
print(f"Average : {round(average, 2)}")
print(f"GPA : {round(gpa, 2)}")
print(f"Scholarship : {scholarship} KZT")
print("=" * 30)

# d
print("Scholarship granted:", average >= 90)
print("Perfect score:", average == 100)