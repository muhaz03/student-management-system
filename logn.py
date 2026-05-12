import json
def log():
    username = input("Enter login username: ")
    password = input("Enter login password: ")

    with open("user.json", "r") as file:
        users = json.load(file)

    found = False

    for user in users:
        if user["username"] == username and user["password"] == password:
            print("Login successful")
            found = True
            from main import menu
            menu()
            break

    if not found:
        print("Invalid username or password")
        log_or_not=input("if you want got to signup please enter 1.:" \
        "otherwise enter 0")
        if log_or_not=="1":
            from signup import sign
            sign()
        elif log_or_not=="0":

            log()
        else :
            print("input invalid")    
log()
      
        