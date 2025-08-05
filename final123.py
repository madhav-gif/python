#Welcome to the Student/Teacher/Admin Management System.
# 1.Registration and Login.
# 2.checking duplication email.
# 3.Role-based Menus(Student/Teacher/Admin).
# 4.Adding/Viewing Marks.
# 5.Updating Profile.
# 6.Admin Account Deletion.


# Add Marks
def add_marks():
    student_email = input("Enter the student's email to assign marks: ").strip().lower()
    try:
        subject_count = int(input("Enter total subjects: "))
    except ValueError:
        print("❌ Invalid number entered.")
        return

    marks_details = []
    for i in range(subject_count):
        sub_name = input("Enter subject name: ").strip()
        sub_marks = input(f"Enter {sub_name} marks: ").strip()
        marks_details.append(sub_name)
        marks_details.append(sub_marks)

    complete_marks_details = f"{student_email}," + ",".join(marks_details) + "\n"
    with open("marks.txt", "a") as file:
        file.write(complete_marks_details)

    print("✅ Marks added successfully.\n")

#To check for duplication email.
def is_email_registered(email):
    try:
        with open("user.txt", "r") as f:
            for line in f:
                existing_email = line.strip().split(",")[0].lower()
                if existing_email == email.lower():
                    return True
    except FileNotFoundError:
        return False
    return False
   

# Signup function
def signup():
    role = input("Enter the role (student/teacher/admin): ").strip().lower()
    email = input(f"Enter {role.title()} email: ").strip().lower()

    if is_email_registered(email):
        print("This email is already registerd. Please login or use a different email.")
        return
    
    password = input(f"Enter {role.title()} password: ").strip()
    name = input(f"Enter {role.title()} name: ").strip().capitalize()
    age = input(f"Enter {role.title()} age: ").strip()
    dept = input(f"Enter {role.title()} department: ").strip().title()

    with open("user.txt", "a") as f:
        details = f"{email},{password},{age},{name},{role},{dept}\n"
        f.write(details)

    print(f"✅ {role.title()} registration successful.\n")

# Login function
def login():
    email = input("Enter your email: ").strip().lower()
    password = input("Enter your password: ").strip()

    with open("user.txt", "r") as f:
        data = f.readlines()
        for line in data:
            user_detail = line.strip().split(",")
            if len(user_detail) != 6:
                continue
            if user_detail[0].strip().lower() == email and user_detail[1] == password:
                role = user_detail[4]
                name = user_detail[3]
                print(f"\n Login successful  ✅ !☺️ Welcome 🤝 {name.title()}")
                if role == "teacher":
                    teacher_menu(email, name)
                elif role == "student":
                    student_menu(email, name)
                elif role == "admin":
                    admin_menu(email, name)
                return
        print("❌ Invalid email or password. Please try again ! 🙂.")

# Teacher Menu
def teacher_menu(email, name):
    while True:
        print(f"\nWelcome, {name.title()}! ")
        print("Teacher Menu:")
        print("1. Add student marks")
        print("2. View students marks by name or department")
        print("3. Update Profile")
        print("4. Logout")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_marks()
        elif choice == "2":
            view_marks_by_name_or_dept()
        elif choice == "3":
            update_profile(email)
        elif choice == "4":
            print("Logged out. Thank you! 😊")
            break
        else:
            print("❌ Invalid choice. Please enter a valid choice.")

# Student Menu
def student_menu(email, name):
    while True:
        print(f"\nWelcome Dear 🙋‍♂️, {name.title()}! ")
        print("Student Menu:")
        print("1. View my marks")
        print("2. Update my profile")
        print("3. Logout")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            view_student_marks(email)
        elif choice == "2":
            update_profile(email)
        elif choice == "3":
            print("Logged out.Thankyou ☺️☺️☺️")
            break
        else:
            print("❌ Invalid choice. Please enter a valid choice!")

# Admin Menu
def admin_menu(email, name):
    while True:
        print(f"\nWelcome, {name.title()}!")
        print("Admin Menu:")
        print("1. Add student marks")
        print("2. View students marks by name or department")
        print("3. Update Profile")
        print("4. Delete Account")
        print("5. Logout")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_marks()
        elif choice == "2":
            view_marks_by_name_or_dept()
        elif choice == "3":
            update_profile(email)
        elif choice == "4":
            delete_account()
        elif choice == "5":
            print("Logged out. Have a good day! 😊")
            break
        else:
            print("❌ Invalid choice. Please enter a valid option!")

# View student's own marks
def view_student_marks(email):
    print("\nYour Marks:")
    found = False
    try:
        with open("marks.txt", "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if parts[0].strip().lower() == email.strip().lower():
                    for i in range(1, len(parts), 2):
                        subject = parts[i]
                        marks = parts[i + 1] if i + 1 < len(parts) else "N/A"
                        print(f"{subject}: {marks}")
                    found = True
        if not found:
            print("❌ No marks found for your account.")
    except FileNotFoundError:
        print("❌ No marks file found.")

# Update profile
def update_profile(email):
    updated_lines = []
    found = False

    with open("user.txt", "r") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) != 6:
                updated_lines.append(line)
                continue

            if parts[0].strip().lower() == email.strip().lower():
                print("\nUpdate Profile")
                new_password = input("Enter new password: ").strip()
                new_name = input("Enter new name: ").strip().capitalize()
                new_age = input("Enter new age: ").strip()
                new_dept = input("Enter new department: ").strip().lower()
                updated_line = f"{email},{new_password},{new_age},{new_name},{parts[4]},{new_dept}\n"
                updated_lines.append(updated_line)
                found = True
                print("✅ Profile updated successfully.")
            else:
                updated_lines.append(line)

    if found:
        with open("user.txt", "w") as f:
            f.writelines(updated_lines)
    else:
        print("❌ Profile not found.")

# View marks by name or department
def view_marks_by_name_or_dept():
    try:
        users = {}
        with open("user.txt", "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) != 6:
                    continue
                email, _, _, name, role, dept = parts
                if role.lower() == "student":
                    users[email.strip().lower()] = {
                        "name": name.strip().lower(),
                        "dept": dept.strip().lower()
                    }

        print("\nView Student Marks")
        print("1. View by Student Name")
        print("2. View by Department")
        choice = input("Enter your choice: ").strip()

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
                email = parts[0].strip().lower()
                student = users.get(email)
                if not student:
                    continue

                name_match = student["name"] == filter_value
                dept_match = student["dept"] == filter_value

                if (filter_type == "name" and name_match) or (filter_type == "dept" and dept_match):
                    for i in range(1, len(parts), 2):
                        subject = parts[i]
                        marks = parts[i + 1] if i + 1 < len(parts) else "N/A"
                        print(f"{student['name'].title()} ({student['dept']}) - Subject: {subject}, Marks: {marks}")
                    found = True

        if not found:
            print("❌ Records not found.")

    except FileNotFoundError as e:
        print(f"Required file not found: {e}")

# Admin: Delete Account
def delete_account():
    email_to_delete = input("Enter the email of the account to delete: ").strip().lower()
    updated_lines = []
    deleted = False

    with open("user.txt", "r") as f:
        for line in f:
            if line.strip().split(",")[0].lower() != email_to_delete:
                updated_lines.append(line)
            else:
                deleted = True

    if deleted:
        with open("user.txt", "w") as f:
            f.writelines(updated_lines)
        print("✅ Account deleted successfully.")
    else:
        print("❌ Account not found.")

# Main Program
def main():
    while True:
        print("\nWelcome to the Student/Teacher/Admin Management System")
        print("1. Login")
        print("2. Register")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            login()
        elif choice == "2":
            signup()
        elif choice == "3":
            print("Goodbye 🙋🏿 Have a good day!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

main()
