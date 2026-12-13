import threading ,time
def work():
    time.sleep(2)
    print("Worker done")
threads = []
for i in range(3):
    t = threading.Thread(target=work)
    threads.append(t)
    t.start()          # start ALL first

for t in threads:
    t.join()           # then join ALL

print("All threads finished")  