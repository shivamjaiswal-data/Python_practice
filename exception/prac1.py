# try:
#     a = int("hello")

# except Exception as e:
#     print("Error:", e)

try:

    a = int(input("Enter a number: "))

    try:
        result = 100 / a
        print(result)

    except ZeroDivisionError:
        print("Division by zero is not allowed")

except ValueError:
    print("Enter a valid integer")

    