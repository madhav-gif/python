def signup():
    role=input("enter the role(student/teacher/admin)").strip().lower()
    email=input(f"enter{role.title()} email:").strip().lower()
    password=input(f"enter {role.title()} password :").strip()
    name=input(f"enter{role.title()} name :").strip().capitalize()
    age=input(f"enter {role.title()} age").strip()
    department=input(f"enter{role.title()} age :").strip().title()

    with open("user.txt","a")as file:
        details=f"{email},{password},{name},{age},{department}\n"
        file.write(details)
    print(f"✅{role.title()} Registration successful")            
