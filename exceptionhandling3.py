try:
    a = 10
    b = 2
    print(a/b)
except ZeroDivisionError as zde:
    print("Error: Division by zero is not allowed.")
except Exception as e:   
    print(f"An unexpected error occurred: {e}")