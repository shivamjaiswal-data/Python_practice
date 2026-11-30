import threading
import time

lock  = threading.Lock()
balance = 1000


def withdraw():

    global balance
    lock.acquire()

    if balance >= 800:

        temp = balance

        time.sleep(1)

        balance = temp - 800
        print("Withdrawal successful")

    else:
        print("Insufficient balance")
    lock.release()


t1 = threading.Thread(target=withdraw)
t2 = threading.Thread(target=withdraw)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final Balance:",balance )
