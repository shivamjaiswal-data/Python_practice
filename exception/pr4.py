class InvalidAmountError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass
class InvalidAccountError(Exception):
    pass


class BankAmount:
    def __init__(self,name,account_no,balance):
        self.__name = ""
        self.__account_no = 0
        self.__balance = 0 


        self.set_name(name)
        self.set_acc_no(account_no)
        self.set_balance(balance)


    def get_name(self):
        return self.__name

    def set_name(self,new_name):
        if not isinstance (new_name,str) or new_name.strip()=="":
            raise InvalidAccountError ("Name can not be empty or invalid letters ")
        self.__name = new_name

    def get_account_no(self):
        return self.__account_no
    def set_acc_no (self,Acount_no):
        if not isinstance(Acount_no, int) or isinstance(Acount_no, bool):
            raise InvalidAccountError ("acc no is must be integer")

        if Acount_no <= 0:
            raise InvalidAccountError("Invalid account number")

        self.__account_no = Acount_no

    def get_balance(self):
      return self.__balance

    
    def set_balance(self, new_balance):

        if not isinstance(new_balance, (int, float)) or isinstance(new_balance, bool):
            raise InvalidAmountError("Balance must be numeric")

        if new_balance < 0:
            raise InvalidAmountError("Balance cannot be negative")

        self.__balance = new_balance

    
    def deposite(self,amount):
        if not isinstance(amount,(int,float)) or isinstance (amount,bool):
            raise InvalidAmountError("Enter a numeric Amount ")

        if amount <= 0:
            raise InvalidAmountError("amount must be an positive ")
        self.set_balance(self.__balance + amount)


    def withdraw(self,amount):
        if not isinstance(amount,(int,float))or isinstance(amount,bool):
            raise InvalidAmountError("Enter a numeric amount")
        if amount <= 0:
            raise InvalidAmountError("Withdrawal must be greater than zero")
        if amount > self.__balance :
            raise InsufficientBalanceError("insufficient Balance")

        self.set_balance(self.__balance - amount)


    #display Method 

    def display(self):
        print("Account Holder : ", self.get_name())
        print("Account Number : ", self.get_account_no())
        print("Current Number : ", self.get_balance())



try :
    b1 = BankAmount("Shivam", 101, 10000)

    print("Account Created Succesfully")

except (InvalidAccountError,InvalidAmountError) as e :
    print("Acc creation failed ", e)

else:
    b1.display()

    print("\n ---Deposite Transaction ----")

    try:
        b1.deposite(5000)

    except InvalidAmountError as e :
        print("Deposite Failed ",e)

    else:
        print("deposite has succesful")

    finally:
        print("Deposite Has completed")

    print("\n--- Withdrawal Transaction ---")

    try:

        b1.withdraw(2000)

    except InvalidAmountError as e:

        print("Withdrawal Failed:", e)

    except InsufficientBalanceError as e:

        print("Withdrawal Failed:", e)

    else:

        print("Withdrawal Successful")

    finally:

        print("Withdrawal Process Completed")


    # Final Details

    print("\n--- Final Account Details ---")

    b1.display()




        
