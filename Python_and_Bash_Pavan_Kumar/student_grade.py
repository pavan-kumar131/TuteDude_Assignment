students = {
    "Pavan" : "A",
    "Anil" : "B",
    "Anuj" : "C",
    "Kali" : "D"

}

name = input("Enter the Name: " )
grade = input ("Enter the Grade: ")

if name in students :
    students[name] = grade 
    print("Students grades are updated successfully." )

else: 
    students[name] =grade 
    print("New Student added successfully. ")

print("\nAll Student Grades: ")

for name, grade in students.items():
    print(name, ":", grade )