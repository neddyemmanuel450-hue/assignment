score=int(input("Please enter your score:"))
# Check which grade the score falls into
if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
elif score >= 60:
    grade = 'D'
else:
    grade = 'F'
    print("Your grade is:",grade)
    if grade =='A' or grade =='B' or grade =='C':
        print("Pass")
    else:
        print("Fail")
