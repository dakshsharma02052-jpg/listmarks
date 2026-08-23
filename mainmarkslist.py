# First code
Marks = []
n = int(input("Enter the number of Marks: "))
for i in range(n):
    x = int(input("Enter Marks:"))
    Marks.append(x)
print(Marks)
print(f"Total Marks: {sum(Marks)}")
print(f"Average Marks: {sum(Marks) / n}")
print(f"Maximum Marks: {max(Marks)}")
print(f"Minimum Marks: {min(Marks)}")
passed = 0
for mark in Marks:
    if mark > 40:
        passed += 1
failed = n - passed
print(f"Passed: {passed} \nFailed: {failed}")

# NEW CODE - Second
student = int(input("Enter the number of the student:"))
subject = int(input("Enter the number of the subject:"))
for i in range(student):
    print("student", i+1)
    marks = []
    for j in range(subject):
        x = int(input("Enter Marks:"))
        marks.append(x)
    print(marks)
    print(f"Total Marks: {sum(marks)}")
    print(f"Average Marks: {sum(marks) / subject}")
    print(f"Maximum Marks: {max(marks)}")
    print(f"Minimum Marks: {min(marks)}")
    passed = 0
    for mark in marks:
        if mark > 40:
            passed += 1
    failed = subject - passed
    print(f"Passed: {passed} \nFailed: {failed}")