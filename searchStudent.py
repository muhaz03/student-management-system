import json

def search_student():
    try:
        with open("students.json", "r") as f:
            data = json.load(f)
    except:
        print("No data file found!")
        return

    if not data:
        print("No students available!")
        return
 
    search = input("Enter Roll Number or Name to search: ")

    found = False

    for student in data:
        # ID match or Name match
        if str(student["roll"]) == search or student["name"].lower() == search.lower():
            print("\n--- Student Found ---")
            print(f"roll   : {student['roll']}")
            print(f"Name : {student['name']}")
            print(f"Mark : {student['mark']}")
            found = True
            break

    if not found:
        print("Student not found!")

