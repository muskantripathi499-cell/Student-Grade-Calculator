print("Welcome to student Grade Calculator!")

name = input("Enter your name: ")

marks = float(input("Enter marks (0-100): "))
if marks < 0 or marks > 100:
			  print("Invalid marks! Please enter marks between zero and hundred.")
	
if marks >= 90:
	grade = "A+"
elif marks >= 80:
	grade = "A"
elif marks >= 70:
	grade = "B"
elif marks >= 60:
	grade = "c"
elif marks >= 50:
	grade = "D"
elif marks >= 40:
	grade = "E"
else: 
	grade = "Fail"

print("\n--- Student Result ---")
print("Student Name:", name)
print("Marks:", marks)
print("Grade:", grade)

if marks >= 40:
	print("Status: Pass")
else:
	print("status: Fail")
