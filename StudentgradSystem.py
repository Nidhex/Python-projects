# inititlization  divctionary\
student_grades={ }

# add a newstudent
def add_student(name,grade):
    student_grades[name] =grade
    print(f"added {name} with a {grade}")


## update student
def update_student(name,grade):
    if name in student_grades:
        student_grades[name] = grade
        print(f"{name} with marks are updated {grade}")
    
    else:
        print(f"{name} is not found!")

# del a student

def delete_student(name):
    if name in student_grades:
        del student_grades[name]
        print(f"{name} has beeen successfully deleted")
    else:
        print(f"{name} is not found!")

## view all student
def  display_all_students():
    if student_grades:
        for name,grade in student_grades.items():
            print(f"{name}:{grade}")
    else:
        print("No students found/added")

def main():
    while True:
        print("\n student Grades Management System")
       
        print("1. ADD Student")
        print("2. Update  Student")
        print("3. Delete  Student")
        print("4. View  Student")
        print("5. Exit")
    
        choice= int(input("Enter your choice ="))
        if choice==1:
            name = input("Enter student  name=")
            grade = int(input("Enter student grade ="))
            add_student(name,grade)

        elif choice==2:
            name = input("Enter student name =")
            grade = int(input("enter student grade = "))
            update_student(name,grade)

        elif choice==3:
            name = input("Enter student name =")
            delete_student(name)
        
        elif choice==4:
            display_all_students()

        elif choice==5:
            print("Closing the program....")
            break

        else:
            print("Invalid input")
        main()




        