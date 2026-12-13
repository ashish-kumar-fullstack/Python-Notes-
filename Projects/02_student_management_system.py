students= []

def add_student():
    roll_no = int(input("Enter the roll number: "))
    if roll_no in [student["roll_no"] for student in students]:
        print("Roll number already exists!")
    else:
        name = input("Enter the name: ")
        class_name = input("Enter the class: ")
        grade = input("Enter the grade: ")
        students.append({"roll_no": roll_no, "name": name, "class": class_name, "grade": grade})
        print("Student added successfully!")
        
def view_all_students():
    if len(students) == 0:
        print("No students available.")
    else:
        print("All students:")
        for student in students:
            print(f"Roll No: {student['roll_no']}, Name: {student['name']}, Class: {student['class']}, Grade: {student['grade']}")

def search_student():
    roll_no = int(input("Enter the roll number to search: "))
    for student in students:
        if student["roll_no"] == roll_no:
            print(f"******Student found******* \n {student['name']}, {student['class']}, {student['grade']}")
            return
    else:
        print("Student not found.")

def update_student():
    roll_no = int(input("Enter the roll number to update: "))
    for student in students:
        if student["roll_no"] == roll_no:
            name = input("Enter the new name: ")
            class_name = input("Enter the new class: ")
            grade = input("Enter the new grade: ")
            student["name"] = name
            student["class"] = class_name
            student["grade"] = grade
            print("Student updated successfully!")
            return
    else:
        print("Student not found.")
        
while True:
    print("******Student Management System******")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        add_student()
    elif choice == 2:
        view_all_students()
    elif choice == 3:
        search_student()
    elif choice == 4:
        update_student()
    elif choice == 5:
        print("******Thank you for using the system******")
        break
    else:
        print("Invalid choice. Please try again.")
    
    