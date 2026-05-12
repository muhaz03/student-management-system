import json
def add_student():
    name=input("enter student name:")
    roll=input("enter student roll number:")
    mark=input("enter student mark:")

    new_student = {
        "name":name,
        "roll":roll,
        "mark":mark
    }
    try:
        with open("students.json", "r") as file:
            data = json.load(file)
    except:
        data = []
    for i in data:
        if i["roll"] == roll:
            print("Roll number already exists!")
            return

    data.append(new_student)

    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Student added successfully!")

