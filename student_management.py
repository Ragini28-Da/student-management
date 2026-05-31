import csv
import os

filename = "students.csv"

#Create file if not exists
if not os.path.exists(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Age", "Course"])


# Add Student
def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([sid, name, age, course])

    print("Student Added Successfully!")


# View Students
def view_students():
    with open(filename, "r") as file:
        reader = csv.reader(file)

        print("\nStudent Records:")
        for row in reader:
            print(row)



# Search Student
def search_student():
    search_id = input("Enter Student ID to search: ")

    found = False

    with open(filename, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) > 0 and row[0] == search_id:
                print("Student Found:")
                print(row)
                found = True
                break

    if not found:
        print("Student not found")


# Delete Student
def delete_student():
    delete_id = input("Enter Student ID to delete: ")

    rows = []

    with open(filename, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) > 0 and row[0] != delete_id:
                rows.append(row)

    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print("Student Deleted Successfully!")


# Main Menu
while True:
    print("\n----- Student Management System -----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice")