Marks = int(input("Enter your Marks:"))
Attendance = int(input("Enter your Attendance:"))
has_medical_note = False

if Marks >= 40 and (Attendance >= 75 or has_medical_note):
    print("Eligible / pass")
    if Marks >= 85:
       print("Grade: A")
    elif Marks >= 60:
       print("Grade: B") 
    else:
       print("Grade: C")
elif not (Marks >= 40):
     print("Not Eligible: Marks below passing threshold")
else:
 print("Not eligible: Attendance below requirement")