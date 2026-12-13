# Instagram Login Logout

is_login = False 

# profile data 

name = "Ashish"
username = "ashishprajaptii"
folowers = 1783
password = "ashish123"

def login():
    global is_login
    pw= input("Enter password: ")
    if pw == password:
        print("Login successful.")
        is_login = True
    else:
        print("Login password is incorrect.")
        is_login = False
    
    is_login = True
    
def logout():
    global is_login
    is_login = False
    
def profile():
    if is_login:
        print(f"Name: {name}")
        print(f"Username: {username}")
        print(f"Followers: {folowers}")
    else:
        print("Please login to view profile.")
        

while True:
    print("\nInstagram Menu:")
    print("1. Login")
    print("2. Logout")
    print("3. View Profile")
    print("4. Exit")
    
    choice = input("Enter your choice (1-4): ")
    
    if choice == '1':
        login()
        print("Logged in successfully.")
    elif choice == '2':
        logout()
        print("Logged out successfully.")
    elif choice == '3':
        profile()
    elif choice == '4':
        print("Exiting...")
        break
    else:
        print("Wrong choice. Please try again.")