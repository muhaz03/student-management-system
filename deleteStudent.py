import json

def delete_student():
    try:
        with open("students.json", "r") as f:
            data = json.load(f)
    except:
        print("No data file found!")
        return

    if not data:
        print("No students available!")
        return

    delete_roll = input("Enter student Roll Number to delete: ")

    new_data = []
    found = False

    for student in data:

       
        if str(student["roll"]) == delete_roll:
            found = True
            print(student["name"],"will be deleted")
            print("Student deleted successfully!")
        else:
            new_data.append(student)

    with open("students.json", "w") as f:
        json.dump(new_data, f, indent=4)

    if not found:
        print("Student not found!")
