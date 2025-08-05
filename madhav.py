# Signup function
def signup():
    role = input("Enter the role (student/teacher): ").strip().lower()
    if role != "student" and role != "teacher":
        print("❌ Invalid role. Please enter only 'student' or 'teacher'.")
        return
    
    if role == "teacher":
        print("\n Teacher Registration : ")
        email = input("Enter teacher email: ").strip()
        password = input("Enter teacher password: ")
        name = input("Enter teacher name: ")
        age = int(input("Enter teacher age: "))
        dept = input("Enter teacher department: ")
    
    elif role == "student":
        print("\n Student Registration ")
        email = input("Enter student email: ").strip()
        password = input("Enter student password: ")
        name = input("Enter student name: ")
        age = int(input("Enter student age: "))
        dept = input("Enter student department: ")

    with open("user.txt", "a") as f:
        details = f"{email},{password},{age},{name},{role},{dept}\n"
        f.write(details)

    print(f"✅ {role.title()} registration successful.\n")


# Login function
def login():
    email = input("Enter your email: ")
    password = input("Enter your password: ")
    with open("user.txt", "r") as f:
        data = f.readlines()
        for line in data:
            user_detail = line.strip().split(",")
            if user_detail[0] == email and user_detail[1] == password:
                role = user_detail[4].lower() 
                print(f"Welcome 🤝 {user_detail[3]}")
                if role == "teacher":
                    teacher_menu()
                elif role == "student":
                    view_student_marks(email)
                return
        print("❌ Invalid email or password. Please try again.") 

# Teacher Menu
def teacher_menu():
    while True:
        print("\nTeacher Menu:")
        print("1. Add student marks")
        print("2. View students marks by name or department")
        print("3. Logout")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_marks()
        elif choice=="2":
            view_marks_by_name_or_dept()  
        elif choice == "3":
            print("Logged out.")
            break
        else:
            print("❌ Invalid choice. Please try again.")

# Add Marks
def add_marks():
    student_email = input("Enter the student's email to assign marks: ")
    subject = input("Enter subject: ")
    marks = input("Enter marks: ")
    with open("marks.txt", "a") as f:
        f.write(f"{student_email},{subject},{marks}\n")
    print("✅ Marks added successfully.\n")

# View students own marks
def view_student_marks(email):
    print("\nYour Marks:")
    found = False
    try:
        with open("marks.txt", "r") as f:
            for line in f:
                stu_email, subject, marks = line.strip().split(",")
                if stu_email == email:
                    print(f"{subject}: {marks}")
                    found = True
        if not found:
            print("No marks found.")
    except FileNotFoundError:
        print("No marks file found yet.")

# View marks by name or department
def view_marks_by_name_or_dept():
    try:
        users = {}
        with open("user.txt", "r") as f:
            for line in f:
                email, _, _, name, role, dept = line.strip().split(",")
                if role.lower() == "student":
                    users[email] = {"name": name, "dept": dept}

        print("\nView Student Marks")
        print("1. View by Student Name")
        print("2. View by Department")
        choice = input("Enter your choice: ")

        if choice == "1":
            filter_type = "name"
            filter_value = input("Enter student name: ").strip().lower()
        elif choice == "2":
            filter_type = "dept"
            filter_value = input("Enter department name: ").strip().lower()
        else:
            print("❌ Invalid choice.")
            return

        found = False
        with open("marks.txt", "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) != 6:
                    continue
                email, subject, marks = parts
                student = users.get(email)
                if not student:
                    continue

                name_match = student["name"].strip().lower() == filter_value
                dept_match = student["dept"].strip().lower() == filter_value

                if (filter_type == "name" and name_match) or \
                   (filter_type == "dept" and dept_match):
                    print(f"{student['name']} ({student['dept']}) - Subject: {subject}, Marks: {marks}")
                    found = True


        if not found:
            print("❌  Matching records not found.")

    except FileNotFoundError as e:
        print(f"Required file not found: {e}")

# Main Program
def main():
    while True:
        print("\nWelcome to the (Student\Teacher) Management System")
        print("1. Login")
        print("2. Register")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            login()  
        elif choice == "2":
            signup()  
        elif choice == "3":
            print("Goodbye ....🙋🏿   Have a good day !")
            break
        else:
            print("❌ Invalid choice. Try again.")
main()
