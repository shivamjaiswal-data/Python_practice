import threading, time

def task(name):
    for i in range(3):
        print(name, i)
        time.sleep(1)

# t1 = threading.Thread(target=task, args=("T1",))
# t2 = threading.Thread(target=task, args=("T2",))
# t1.start()
# t2.start()


# import threading, time

# def work():
#     time.sleep(2)
#     print("Worker done")

t = threading.Thread(target=task, args =("T1",))
t2 = threading.Thread(target=task, args=("T2",))

# t.start()
# print("Main done")
# Output:
# Main done
# Worker done      (main didn't wait)

t.start()
t2.start()

t.join()
t2.join()
print("Main done")
# Output:
# Worker done
# Main done        (main waited)