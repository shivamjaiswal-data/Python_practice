# class Bank_Acc :
#     def __init__(self,name,Balance):
#         self.name = name
#         self.__Balance = Balance



#     #getter
#     @property
#     def bal(self):
#         return self.__Balance

#     @bal.setter

#     def bal (self,newbal):
#        if newbal > 0 :
#            self.__Balance = self.__Balance + newbal
#            print("Amount deposited")

#        else:
#            print("Invalid Deposit Amount")

#     def withdraw(self,amount):
#         if amount <= 0 :
#             print("Amount is invalid  ")
#         elif self.__Balance < amount :
#             print("Insufficient Balance ")
#         else:
#             self.__Balance  = self.__Balance - amount
#             print("Withdrwal succesfull")
#             print("your current bank balenc : ", self.bal)



#     def deposit(self,amount):
#         if amount > 0 :
#             self.__Balance = self.__Balance + amount
#             print("Succesfull amount Depositted")
#         else:
#             print("Invalid Depositted amount")

#     def display(self):
#         print("Bank Name   : --   " , self.name)
#         print("Current Bank Balance    : --   ", self.bal)


# s1 = Bank_Acc("Union Bank of India", 10000)

# s1.deposit(4000)
# s1.withdraw(3000)
# s1.display()

    