
# Vulnerable Login Application

USERNAME = "admin"
PASSWORD = "admin123"

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == USERNAME and password == PASSWORD:
        print("Login successful!")
    else:
        print("Invalid username or password.")

login()
