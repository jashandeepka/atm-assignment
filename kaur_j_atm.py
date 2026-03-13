"""
Assignment 3 - ATM Simulator

Course :Software Development Fundamentals
Name : Jashandeep kaur
Date: 13 March, 2026

Description:
This program simulates a simple ATM system.It allows the user to deposit
money,withdraw money and check their balance. All sections are recorded 
in a log file . This program also logs events such as invalid menu 
selections and insufficient funds.
"""

import random
import time
import os
from datetime import datetime

customer_balance = round(random.uniform(-1000.00,10000.00),2)

log_file = open("atm_simulator.log", "a")
log_file.write(f"{datetime.now()}::ATM Started::NULL\n")

while True:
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

    if selection.upper() == "Q":
        log_file.write(f"{datetime.now()}::ATM Ended::NULL\n")
        log_file.close()
        break
                          
    elif selection.upper() not in ["D", "W", "Q"]:
          print()
          print("****************************************")
          print("           INVALID SELECTION")
          print("****************************************")

          log_file.write(f"{datetime.now()}::Invalid Selection::{selection}\n")

          time.sleep(3)
          os.system("cls")
 
    elif selection.upper() in ["D", "W"]:
         amount = float(input("Enter the transaction amount: "))

         while amount <= 0:
               print("[!] Invalid transaction amount!")
               amount = float(input("Enter the transaction amount: "))

    if selection.upper() == "D":
        customer_balance = customer_balance + amount

        log_file.write(f"{datetime.now()}::Deposit Made::{amount}\n")
        
        print()
        print("****************************************")
        print(f"   Your current balance is: ${customer_balance:,.2f}")
        print("****************************************")
        time.sleep(3)
        os.system("cls")

    elif selection.upper() == "W":
        if amount > customer_balance:
           print()
           print("****************************************")
           print("           INSUFFICIENT FUNDS")
           print("****************************************")

           log_file.write(f"{datetime.now()}::Withdrawal Failed - Insufficient Funds::{amount}\n")

           time.sleep(3)
           os.system("cls")

        else:
           customer_balance = customer_balance - amount

           log_file.write(f"{datetime.now()}::Withdrawal Made::{amount}\n")

           print()
           print("****************************************")
           print(f"   Your current balance is: ${customer_balance:,.2f}")
           print("****************************************")
           time.sleep(3)
           os.system("cls")
        


        