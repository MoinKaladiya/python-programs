print("Enter marks for 4 subjects (out of 100):")

sub1 = float(input("Enter marks for Subject 1: "))
sub2 = float(input("Enter marks for Subject 2: "))
sub3 = float(input("Enter marks for Subject 3: "))
sub4 = float(input("Enter marks for Subject 4: "))

total_marks = sub1 + sub2 + sub3 + sub4
percentage = total_marks / 4

grade = ""
if sub1M=33 OR sub2 -<33 OR SU

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "Fail"

print("Total Marks:", total_marks)
print("Percentage:", percentage)
print("Grade:", grade)