#Banking Application using While loop
# balance = 8000
# min_balance = 2000

# running = True

# while running:

#     print("1.Withdraw")
#     print("2.Deposit")
#     print("3.Check Balance")
#     print("4.Exit")

#     choice = int(input("Enter Your Choice :"))

#     if choice == 1:
#         withdraw = int(input("Enter Amount to Withdraw"))
#         if balance - withdraw < min_balance:
#             print("Withdrawal Denied.Minimum Balance Requirement Not Met")
#         else:
#             balance = balance - withdraw
#             print("Withdrawal Successful")
#             print(f"New Balance:{balance}")
#     elif choice == 2:
#         deposit = int(input("Enter Amount to Deposit"))
#         balance = balance + deposit
#         print("Deposit Successful")
#         print(f"New Balance:{balance}")
#     elif choice == 3:
#         print(f"Current Balance:{balance}")
#     elif choice == 4:
#         print("Thank You for Banking with Us")
#         running = False
#     else:
#         print("Invalid Choice")








# Banking Application using Functions
# balance = 8000
# min_balance = 2000

# def withdraw(balance, min_balance):
#     withdraw = int(input("Enter Amount to Withdraw"))
#     if balance - withdraw < min_balance:
#         print("Withdrawal Denied.Minimum Balance Requirement Not Met")
#     else:
#         balance = balance - withdraw
#         print("Withdrawal Successful")
#         print(f"New Balance:{balance}")
#     return balance

# def deposit(balance):
#     deposit = int(input("Enter Amount to Deposit"))
#     balance = balance + deposit
#     print("Deposit Successful")
#     print(f"New Balance:{balance}")
#     return balance

# def check_balance(balance):
#     print(f"Current Balance: {balance}")

# running = True

# while running:
#     print("1. Withdraw")
#     print("2. Deposit")
#     print("3. Check Balance")
#     print("4. Exit")


#     choice = int(input("Enter Your Choice: "))

#     if choice == 1:
#         balance = withdraw(balance, min_balance)
#     elif choice == 2:
#         balance = deposit(balance)
#     elif choice == 3:
#         check_balance(balance)
#     elif choice == 4:
#         print("Thank You for Banking with Us.")
#         running = False
#     else:
#         print("Invalid Choice.")



# Banking Application using Try and Accept
# balance = 8000
# min_balance = 2000

# def withdraw(balance, min_balance):
#     withdraw = int(input("Enter Amount to Withdraw"))
#     if balance - withdraw < min_balance:
#         print("Withdrawal Denied.Minimum Balance Requirement Not Met")
#     else:
#         balance = balance - withdraw
#         print("Withdrawal Successful")
#         print(f"New Balance:{balance}")
#     return balance

# def deposit(balance):
#     deposit = int(input("Enter Amount to Deposit"))
#     balance = balance + deposit
#     print("Deposit Successful")
#     print(f"New Balance:{balance}")
#     return balance

# def check_balance(balance):
#     print(f"Current Balance: {balance}")

# running= True

# while running:
#     print("1. Withdraw")
#     print("2. Deposit")
#     print("3. Check Balance")
#     print("4. Exit")

#     try:

#      choice = int(input("Enter Your Choice: "))

#      if choice == 1:
#         balance = withdraw(balance, min_balance)
#      elif choice == 2:
#         balance = deposit(balance)
#      elif choice == 3:
#         check_balance(balance)
#      elif choice == 4:
#         print("Thank You for Banking with Us.")
#         running= False
#      else:
#         print("Invalid Choice.")

#     except ValueError:
#         print("Invalid Input. Please enter a number.")

