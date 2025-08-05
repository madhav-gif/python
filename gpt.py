import hashlib

# ------------------- Utility Functions -------------------
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ------------------- Signup Function -------------------
def signup():
    with open("user.txt", "a") as f:
        email = input("Enter email: ")
        password = hash_password(input("Enter password: "))
        name = input("Enter your name: ")
        age = input("Enter your age: ")
        role = input("Enter role (student/teacher): ").lower()
        dept = input("Enter department: ")

        details = f"{email},{password},{age},{name},{role},{dept}\n"
        f.write(details)
        print("✅ Registration successful.\n")

# ------------------- Login Function -------------------
def login():
    email = input("Enter your email: ")
    password = hash_password(input("Enter your password: "))

    with open("user.txt", "r") as f:
        data = f.readlines()
        for line in data:
            user_detail = line.strip().split(",")
            if user_detail[0] == email and user_detail[1] == password:
                name = user_detail[3]
                role = user_detail[4].lower()

                print(f"\n✅ Welcome {name}!")

                if role == "teacher":
                    teacher_menu()
                elif role == "student":
                    view_student_marks(email)
                return

    print("❌ Invalid email or password. Please try again.")

# ------------------- Teacher Menu -------------------
def teacher_menu():
    while True:
        print("\n📚 Teacher Menu")
        print("1. Add student marks")
        print("2. View marks by name or department")
        print("3. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_marks()
        elif choice == "2":
            view_marks_by_name_or_dept()
        elif choice == "3":
            print("🔒 Logged out.\n")
            break
        else:
            print("❌ Invalid choice. Try again.")

# ------------------- Add Marks -------------------
def add_marks():
    student_email = input("Enter student's email: ")
    subject = input("Enter subject: ")
    marks = input("Enter marks: ")

    with open("marks.txt", "a") as f:
        f.write(f"{student_email},{subject},{marks}\n")
    print("✅ Marks added successfully.\n")

# ------------------- View Student's Own Marks -------------------
def view_student_marks(email):
    print("\n📊 Your Marks:")
    found = False
    with open("marks.txt", "r") as f:
        for line in f:
            stu_email, subject, marks = line.strip().split(",")
            if stu_email == email:
                print(f"{subject}: {marks}")
                found = True
    if not found:
        print("⚠️ No marks found.")

# ------------------- View by Name or Department -------------------
def view_marks_by_name_or_dept():
    try:
        users = {}
        with open("user.txt", "r") as f:
            for line in f:
                email, _, _, name, role, dept = line.strip().split(",")
                if role.lower() == "student":
                    users[email] = {"name": name, "dept": dept}

        print("\n📋 View Student Marks")
        print("1. By Student Name")
        print("2. By Department")
        choice = input("Enter your choice: ")

        filter_type = None
        filter_value = None

        if choice == "1":
            filter_type = "name"
            filter_value = input("Enter student name: ").strip().lower()
        elif choice == "2":
            filter_type = "dept"
            filter_value = input("Enter department: ").strip().lower()
        else:
            print("❌ Invalid choice.")
            return

        found = False
        with open("marks.txt", "r") as f:
            for line in f:
                email, subject, marks = line.strip().split(",")
                student = users.get(email)
                if not student:
                    continue
                if (filter_type == "name" and student["name"].lower() == filter_value) or \
                   (filter_type == "dept" and student["dept"].lower() == filter_value):
                    print(f"{student['name']} ({student['dept']}) - {subject}: {marks}")
                    found = True

        if not found:
            print("⚠️ No matching records found.")

    except FileNotFoundError as e:
        print(f"❌ Required file not found: {e}")

# ------------------- Main Program -------------------
def main():
    while True:
        print("\n🎓 Welcome to Student Management System")
        print("1. Login")
        print("2. Register")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            login()
        elif choice == "2":
            signup()
        elif choice == "3":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

main()
