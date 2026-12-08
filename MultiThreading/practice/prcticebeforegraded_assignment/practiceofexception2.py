# try :
#     int("abc")
# except ValueError as e:
#     raise RuntimeError ("Conversion Failed ") from e 
#     # print(e)



def convert_age(age):
    try:
        return int(age)

    except ValueError as e:
        raise RuntimeError("Age conversion failed") from e


print(convert_age("twenty"))