# from signup import sign
# from logn import log
from addStudent import add_student
from viewStudent import view_students
from searchStudent import search_student
from deleteStudent import delete_student
def menu():
    while True:
        
        print("1. Add Student")
        print("2. View Student")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        
        if choice =="1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice=="4":
            delete_student()    

        elif choice == "5":
            print("logout Successful")
            from logn import log
            log()
            break

        else:
            print("Invalid choice")
menu()           