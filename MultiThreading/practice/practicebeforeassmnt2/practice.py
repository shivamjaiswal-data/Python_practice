import threading 
import time
def count ():
    print("my program has started \n" )
    for i in range (1,7):
        print(i)
        time.sleep(3)
    print ("My program ended")
    time.sleep(3)

def task2():
    print("My prigram task2 has started\n  ")
    for i in (["A" ,"B", "C", "D", "E", "F" ]):
        print(i)
        time.sleep(4)
    print("My prigram task2 has Ended  ")

t1 = threading.Thread(target= count)
t2 = threading.Thread(target = task2)
t1.start()
t2.start()

t1.join()
t2.join()

    
    