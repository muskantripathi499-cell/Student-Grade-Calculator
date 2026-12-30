print("Welcome to student Grade Calculator!")

name = input("Enter your name: ")

marks = float(input("Enter your marks: "))

if marks >= 90:
	grade = "A"
elif marks >= 75:
	grade = "B"
elif marks >= 60:
	grade = "C"
elif marks >= 40:
	grade = "D"
else: 
	grade = "Fail"

print("Student Name:", name)
print("Your Grade:", grade)