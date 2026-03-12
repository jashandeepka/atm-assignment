import random

customer_balance = round(random.uniform(-1000.00,10000.00),2)

print("****************************************")
print("         PIXELL RIVER FINANCIAL")
print("             ATM Simulator")
print()
print(f"   Your current balance is: ${customer_balance:,.2f}")
print()
print("               Deposit: D")
print("              Withdraw: W")
print("                Quit: Q")
print("****************************************")

selection = input("Enter your selection: ")

if selection.upper() not in ["D", "W", "Q"]:
    print()
    print("****************************************")
    print("           INVALID SELECTION")
    print("****************************************")
 
elif selection.upper() in ["D", "W"]:
    amount = float(input("Enter the transaction amount: "))

    while amount <= 0:
        print("[!] Invalid transaction amount!")
        amount = float(input("Enter the transaction amount: "))

    if selection.upper() == "D":
        customer_balance = customer_balance + amount
        print()
        print("****************************************")
        print(f"   Your current balance is: ${customer_balance:,.2f}")
        print("****************************************")

    elif selection.upper() == "W":
        if amount > customer_balance:
           print()
           print("****************************************")
           print("           INSUFFICIENT FUNDS")
           print("****************************************")
        else:
           customer_balance = customer_balance - amount
           print()
           print("****************************************")
           print(f"   Your current balance is: ${customer_balance:,.2f}")
           print("****************************************")
        


        