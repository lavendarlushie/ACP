name = input("Enter student name: ")
marks = float(input("Enter student marks (out of 100): "))

def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"

grade = calculate_grade(marks)

print("\n--- Report Card ---")
print("Name:", name)
print("Marks:", marks)
print("Grade:", grade)
