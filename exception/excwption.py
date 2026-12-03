# try:
#     a = 10
#     b = 0

#     print(a / b)

# except ZeroDivisionError as e:
#     print("Error occurred:", e)
try:

    age = -5

    if age < 0:
        raise ValueError("Age cannot be negative")

    print("Your age is:", age)

except ValueError as e:
    print("Error:", e)