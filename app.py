# ATM system using loops

funds = 100000

while funds > 0:
    withdraw = int(input("Enter amount (0 to exit): "))

    if withdraw == 0:
        print("Transaction cancelled.")
        break

    elif withdraw > funds:
        print("Insufficient funds!")
    else:
        funds -= withdraw
        print("Remaining balance:", funds)
