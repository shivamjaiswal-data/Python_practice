# balance = 1000

# lock = threading.Lock()

def withdraw(amount, name):
    global balance

    print(f"{name} checking balance: {balance}")

    # lock.acquire()

    if balance >= amount:

        # time.sleep(1)

        balance -= amount

        print(f"{name} withdrew: {amount}")
        print(f"Remaining balance: {balance}")

    else:
        print(f"{name}: Insufficient balance")

withdraw(400,"shivam")
withdraw(800,"KK")