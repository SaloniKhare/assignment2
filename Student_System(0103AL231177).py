#NAME-SALONI KHARE
#ENROLLMENT-0103AL231177
#BATCH-5

students={}        
logged_user=None   

#Main function
def main():
    global logged_user
    print("\n--- Student Management System ---")
    response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Show Profile
        4. Update Profile
        5. Logout
        6. Delete Account
        7. Exit

        Select option 1/2/3/4/5/6/7: ''')

    if response=='1':
        register(students)
        # redirect to login after successful registration
        logged_user=login(students)
    elif response=='2':
        if logged_user:
            print(f"Already logged in as {logged_user}. Please logout first.")
        else:
            logged_user=login(students)
    elif response=='3':
        show_profile(students, logged_user)
    elif response=='4':
        update_profile(students, logged_user)
    elif response=='5':
        logged_user=logout(logged_user)
    elif response=='6':
        logged_user=delete_account(students, logged_user)
    elif response=='7':
        terminate()
    else:
        print("Invalid Choice! Please try again.")

    main()  

#Register function
def register(students):
    username=input("Enter username: ")
    if username in students:
        print("Username already exists!")
        return
    password=input("Enter password: ")
    name=input("Enter full name: ")
    roll_no=input("Enter roll number: ")
    course=input("Enter course: ")
    branch=input("Enter branch: ")
    year=input("Enter year of passout: ")
    dob=input("Enter date of birth (DD/MM/YYYY): ")
    email=input("Enter email: ")
    phone=input("Enter phone number: ")
    address=input("Enter address: ")
    cgpa=input("Enter current CGPA: ")
    students[username]={
        "password": password,
        "profile": {
            "Name": name,
            "Roll No": roll_no,
            "Course": course,
            "Branch": branch,
            "Year": year,
            "DOB": dob,
            "Email": email,
            "Phone": phone,
            "Address": address,
            "CGPA": cgpa
        }
    }
    print("Registration successful! Please login now.")

#Login function
def login(students):
    username=input("Enter username: ")
    password=input("Enter password: ")
    if username in students and students[username]["password"]==password:
        print(f"Login successful! Welcome {students[username]['profile']['Name']}")
        return username
    else:
        print("Invalid username or password")
        return None

#Show Profile function
def show_profile(students, logged_user):
    if not logged_user:
        print("You must login first!")
        return
    print("\n--- Student Profile ---")
    profile=students[logged_user]["profile"]
    for key,value in profile.items():
        print(f"{key}: {value}")
    print("------------------------")

#Update Profile function
def update_profile(students, logged_user):
    if not logged_user:
        print("You must login first!")
        return
    profile=students[logged_user]["profile"]
    print("\n--- Update Profile ---")
    for key in profile.keys():
        new_value=input(f"Enter new {key} (leave blank to keep current): ")
        if new_value:
            profile[key]=new_value
    print("Profile updated successfully!")

#Logout function
def logout(logged_user):
    if not logged_user:
        print("No user is logged in. Please login first.")
        return None
    print(f"User {logged_user} logged out successfully!")
    return None

#Delete Account function
def delete_account(students, logged_user):
    if not logged_user:
        print("No user is logged in. Please login first.")
        return None
    confirm=input(f"Are you sure you want to delete account '{logged_user}'? (y/n): ")
    if confirm.lower()=="y":
        students.pop(logged_user, None)
        print(f"Account '{logged_user}' deleted successfully!")
        return None  
    else:
        print("Account deletion cancelled.")
        return logged_user

#Terminate function
def terminate():
    print("Exiting program... Goodbye!")
    exit()

if __name__=="__main__":
    main()
