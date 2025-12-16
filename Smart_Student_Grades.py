subjects = []

while True:
    subject_name = input("Enter subject name (or type done to finish): ")
    if subject_name == "done":
        break
        
    grade_input = input("Enter grade for " + subject_name + ": ")
    grade = float(grade_input)
    
    subject_info = {"Subject": subject_name, "Grade": grade}
    
    subjects.append(subject_info)
    
    print(subject_name + " added successfully!\n")
    
print("All Subjects and Grades:")
for sub in subjects:
    print(sub["Subject"] + ": " + str(sub["Grade"]))

total = 0
for sub in subjects:
    total = total + sub["Grade"]
    
if len(subjects) > 0:
    average = total / len(subjects)
    print("\nAverage grade: " + str(average))
    if average >= 50:
        print("Status: Passed")
    else:
        print("Status: Needs Improvement")
