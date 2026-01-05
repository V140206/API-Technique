try :
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    if password != "vinay123":
        raise ValueError("Incorrect password")
    print("Login successful")
except ValueError as ve:
    print(ve)