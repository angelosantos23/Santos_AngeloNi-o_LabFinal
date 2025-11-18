import math

students = []

print(f"STUDENT GRADE MANAGEMENT SYSTEM")

while True:

    name = input("Enter student name:")

    prelim = float(input("Enter Prelim Grade: "))
    midterm = float(input("Enter Midterm Grade: "))
    final = float(input("Enter Final Grade: "))

    average = (prelim + midterm + final) / 3
    remarks = "Passed" if average >= 75 else "Failed"

    print(f"Average: {average:.2f}")
    print(f"Remarks: {remarks}")

    student_record = {
    "name": name,
    "average": average,
    "remarks": remarks
    }
    students.append(student_record)

    choice = input("Do you want to add another student? (yes/no): ")
    print()
    if choice != "yes":
        break

print("----SUMMARY REPORT----")
print(f"{'Name':<10} | {'Average':<7} | Remarks")
print("-" * 32)

for s in students:
    print(f"{s['name']:<10} | {s['average']:.2f}   | {s['remarks']}")

print()





