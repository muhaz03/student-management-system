import json
def view_students():
    try:
        with open("students.json", "r") as file:
            data = json.load(file)
    except:
        print("No data file found!")
        return

    if not data:
        print("No students found!")
        return

    print("\n--- Student List ---")

    for student in data:
        print(f"Name: {student['name']}")
        print(f"Roll: {student['roll']}")
        print(f"Mark: {student['mark']}")
        print("----------------------")

