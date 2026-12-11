# MODULE 02 - STUDENT RECORD MANAGEMENT SYSTEM
# Functions, Files & Exception Handling

def add_student():
    try:
        name = input("Enter Student Name: ")
        roll = input("Enter Roll No: ")
        marks = int(input("Enter Marks: "))
        
        with open("students.txt", "a") as file:
            file.write(f"{roll},{name},{marks}\n")
        print("Student Added Successfully!")
    except ValueError:
        print("Error: Please enter numbers for marks!")
    except Exception as e:
        print("Error:", e)

def view_students():
    try:
        with open("students.txt", "r") as file:
            data = file.readlines()
            if not data:
                print("No Students Found!")
            else:
                print("\n--- Student Records ---")
                for line in data:
                    roll, name, marks = line.strip().split(",")
                    print(f"Roll: {roll} | Name: {name} | Marks: {marks}")
    except FileNotFoundError:
        print("No file found! Add students first.")
    except Exception as e:
        print("Error:", e)

def search_student():
    try:
        search_roll = input("Enter Roll No to Search: ")
        found = False
        with open("students.txt", "r") as file:
            for line in file:
                roll, name, marks = line.strip().split(",")
                if roll == search_roll:
                    print(f"Found! Name: {name}, Marks: {marks}")
                    found = True
                    break
        if not found:
            print("Student Not Found!")
    except FileNotFoundError:
        print("No file found!")
    except Exception as e:
        print("Error:", e)

# MAIN MENU
while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")
    try:
        choice = int(input("Enter Choice: "))
        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            search_student()
        elif choice == 4:
            print("Thank You! Exiting...")
            break
        else:
            print("Invalid Choice!")
    except ValueError:
        print("Please enter a number 1-4!")
