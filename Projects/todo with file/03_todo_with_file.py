import os
def create_todo():
    title = input("Enter the title of the TODO: ")
    description = input("Enter the description of the TODO: ")
    if(os.path.exists(f"{title.lower()}.txt")):
        print("TODO already exists.")
    else:
        file = open(f"{title}.txt","x")
        file.write(f"{title}\n{description}")
        file.close()
        print("TODO created successfully.")

def view_todo_list():
    todos = os.listdir()
    for todo in todos:
        if(todo == "03_todo_with_file.py"):
            continue
        print(todo.replace(".txt",""))
        
def view_todo():
    title = input("Enter the title of the TODO: ")
    if(os.path.exists(f"{title.lower()}.txt")):
        with open(f"{title.lower()}.txt","r") as file:
            content = file.read()
            print(content)
    else:
        print("TODO does not exist.")

def delete_todo():
    title = input("Enter the title of the TODO: ")
    if(os.path.exists(f"{title.lower()}.txt")):
        os.remove(f"{title.lower()}.txt")
        print("TODO deleted successfully.")
    else:
        print("TODO does not exist.")
    

def update_todo():
    title = input("Enter the title of the TODO: ")
    if(os.path.exists(f"{title.lower()}.txt")):
        with open(f"{title.lower()}.txt","w") as file:
            description = input("Enter the new description of the TODO: ")
            file.write(f"{title}\n{description}")
            file.close()
            print("TODO updated successfully.")
    else:
        print("TODO does not exist.")

while True:
    print("******* TODO Application *******")
    print("1. Create a TODO")
    print("2. View All TODOs")
    print("3. Delete TODO")
    print("4. Update TODO")
    print("5. View TODO")
    print("6. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        create_todo()
    elif choice == "2":
        view_todo_list()
    elif choice == "3":
        delete_todo()
    elif choice == "4":
        update_todo()
    elif choice == "5":
        view_todo()
    elif choice == "6":
        break
    else:
        print("Invalid choice. Please try again.")