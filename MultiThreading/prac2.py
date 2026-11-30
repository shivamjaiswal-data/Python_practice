import threading 
import time

balance  = 1000 

def withdraw ():
    global balance




    if balance > 800:
     temp =  balance
     time.sleep(3)
     balance = temp - 800 
     print("Withdrew Succesfully")


    else:
       print("you have Insuffiecient Balance")
t1 = threading.Thread(target = withdraw)
t2 = threading.Thread(target = withdraw)

t1.start()
t2.start()


t1.join()
t2.join()


print("Final Balance " , balance)

       


