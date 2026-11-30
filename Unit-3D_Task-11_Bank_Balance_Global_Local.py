balance = 1000

def deposit(amount):
    global balance
    balance += amount

def local_balance():
    balance = 500
    print("Local Balance:", balance)

deposit(500)
local_balance()

print("Account Balance:", balance)