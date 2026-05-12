from logn import log
import json
def sign():
    user_name = input("New User Name: ")
    password = input("Set Password: ")
    cfm_password = input("Confirm Password: ")

    if user_name != "":
        if password == cfm_password:

            try:
                with open("user.json", "r") as file:
                    users = json.load(file)
            except:
                users = []

            # check user already exists
            for user in users:
                if user["username"] == user_name:
                    print("User already exists")
                    exit()

            data = {
                "username": user_name,
                "password": password
            }

            users.append(data)

            with open("user.json", "w") as file:
                json.dump(users, file, indent=4)

            print("Signup successful")
            log()

        else:
            print("Password does not match")
    else:
        print("Username cannot be empty")       

sign()