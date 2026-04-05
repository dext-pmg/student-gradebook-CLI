students = {} 
def main():
    while True:
        print("\nStudent Gradebook CLI")
        print("1. Create student")
        print("2. Add grade")
        print("3. View all students")
        print("4. View student report")
        print("5. Update student name")
        print("6. Update grade")
        print("7. Delete grade")
        print("8. Delete student")
        print("9. Exit")
        choice = input("Choose an option: ").strip()
        if choice == '1':
            create_student()
        elif choice == '2':
            add_grade()
        elif choice == '3':
            view_all_students()
        elif choice == '4':
            view_student_report()
        elif choice == '5':
            update_student_name()
        elif choice == '6':
            update_grade()
        elif choice == '7':
            delete_grade()
        elif choice == '8':
            delete_student()
        elif choice == '9':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

def create_student():
    student_id = input("Enter student ID: ").strip()
    if student_id in students:
        print("Student ID already exists.")
        return
    name = input("Enter student name: ").strip()
    students[student_id] = {'name': name, 'grades': []}
    print("Student created successfully.")

def add_grade():
    student_id = input("Enter student ID: ").strip()
    if student_id not in students:
        print("Student not found.")
        return
    subject = input("Enter subject: ").strip()
    try:
        score = float(input("Enter score: ").strip())
    except ValueError:
        print("Invalid score. Must be a number.")
        return
    students[student_id]['grades'].append({'subject': subject, 'score': score})
    print("Grade added successfully.")

def view_all_students():
    if not students:
        print("No students found.")
        return
    print("All Students:")
    for student_id, data in students.items():
        print(f"ID: {student_id}, Name: {data['name']}")

def view_student_report():
    student_id = input("Enter student ID: ").strip()
    if student_id not in students:
        print("Student not found.")
        return
    data = students[student_id]
    print(f"Student ID: {student_id}")
    print(f"Name: {data['name']}")
    if not data['grades']:
        print("No grades recorded.")
    else:
        print("Grades:")
        for grade in data['grades']:
            print(f"  {grade['subject']}: {grade['score']}")

def update_student_name():
    student_id = input("Enter student ID: ").strip()
    if student_id not in students:
        print("Student not found.")
        return
    new_name = input("Enter new name: ").strip()
    students[student_id]['name'] = new_name
    print("Student name updated successfully.")

def update_grade():
    student_id = input("Enter student ID: ").strip()
    if student_id not in students:
        print("Student not found.")
        return
    subject = input("Enter subject: ").strip()
    try:
        new_score = float(input("Enter new score: ").strip())
    except ValueError:
        print("Invalid score. Must be a number.")
        return
    for grade in students[student_id]['grades']:
        if grade['subject'] == subject:
            grade['score'] = new_score
            print("Grade updated successfully.")
            return
    print("Subject not found for this student.")

def delete_grade():
    student_id = input("Enter student ID: ").strip()
    if student_id not in students:
        print("Student not found.")
        return
    subject = input("Enter subject: ").strip()
    grades = students[student_id]['grades']
    for i, grade in enumerate(grades):
        if grade['subject'] == subject:
            del grades[i]
            print("Grade deleted successfully.")
            return
    print("Subject not found for this student.")

def delete_student():
    student_id = input("Enter student ID: ").strip()
    if student_id not in students:
        print("Student not found.")
        return
    del students[student_id]
    print("Student deleted successfully.")

if __name__ == "__main__":
    main()