try : 
    f = open("data.txt", "r")
    print(f.read())
except FileNotFoundError:
    print("Error: The file was not found.")
finally:
    print("file operation completed.")

    try:
        x = int(input())
        print(10 / x)
    except(ValueError, ZeroDivisionError):
        print("Invalid input or division by zero.")