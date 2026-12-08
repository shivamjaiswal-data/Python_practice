try :
    a = int(input("Enter your Number : "))
    print(10/a)

# except ZeroDivisionError:
#     print("cannot devide by 0")

# except ValueError:
#     print ("Enter a valid Number ")


# except (ValueError ,ZeroDivisionError):
#     print("Bad Input ")


except Exception as e :
    print("Error :", e)
    raise # after using this line ,although python has got the error of divisionerror but cause of raise word it 
# didnt handled the errorit gave back and raise original error 


# else :
#     print("Your division was succesful and Result is :",10 /a)

# finally :
#     print("our code has finally run ")
