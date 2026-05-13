subj1 = float(input("Enter the marks of subject 1: "))
subj2 = float(input("Enter the marks of subject 2: "))
subj3 = float(input("Enter the marks of subject 3: "))

total_marks = subj1 + subj2 + subj3
average_marks = total_marks / 3

print("Total marks: ", total_marks)

print("Average marks: ", average_marks)

if average_marks > 80:
    print("Grade: A")

elif average_marks >= 80:
    print("Grade: B")

elif average_marks >= 60:
    print("Grade: C")

elif average_marks >= 50:
    print("Grade: D")

elif average_marks >= 45:
    print("Grade: E")

elif average_marks < 25:
    print("Grade: F")