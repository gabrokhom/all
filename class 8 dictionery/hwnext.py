

accounts = {
    "Ayaan": 5000,
    "Sara": 7200,
    "Riya": 3000
}


def check_balance(name):
    if name in accounts:
        print(name, "Balance =", accounts[name])
    else:
        print("Account not found")

def deposit(name, amount):
    if name in accounts:
        accounts[name] += amount
        print(amount, "added successfully")


check_balance("Ayaan")
deposit("Riya", 500)

# I do not understand how to make the withdraw function.
# Can you help complete the rest?