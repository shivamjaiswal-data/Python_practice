import threading

def greet(name):
    print("Hello", name)

t = threading.Thread(target=greet, args=("Shivam",))
t.start()