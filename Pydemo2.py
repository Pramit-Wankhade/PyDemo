#a = int(input("Enter Age"))
#criteria_age=18

#if a>criteria_age:
    #print('Allowed to vote')

#else:
    #print('Not allowed to vote')


# min_balance=2000
# balance=8000
# with_amt=int(input("Enter Amount to Withdraw"))

# if with_amt>balance:
#      print('Insufficient Balance')

# else:
#      new_balance=balance-with_amt
#      if new_balance<min_balance:
#          print('Withdrawal Denied.Minimum Balance Requirement Not Met')
#      else:
#          print('Withdrawal Successful')
#          print(f"New Balance{new_balance}")


# a=int(input("Enter First Integer"))
# b=int(input("Enter Secenod Integer"))

# print("1.Addition")
# print("2.Subtraction")
# print("3.Division")
# print("4.Multiplication")

# choice=int(input("Enter Your Choice"))

# if choice==1:
#     result=a+b
#     print("Result:",result)
# elif choice==2:
#     result=a-b
#     print("Result:",result)
# elif choice==3:
#     result=a/b
#     print("Result:",result)
# elif choice==4:
#     result=a*b
#     print("Result:",result)
# else:
#     print("Invalid Choice")


# balance=8000
# min_balance=2000

# running=True

# while running:

#  print("1.Withdraw")
#  print("2.Deposit")
#  print("3.Check Balance")
#  print("4.Exit")

#  choice=int(input("Enter Your Choice :"))

#  if choice==1:
#    withdraw=int(input("Enter Amount to Withdraw"))
#    if balance-withdraw<min_balance:
#        print("Withdrawal Denied.Minimum Balance Requirement Not Met")
#    else:
#         balance=balance-withdraw
#         print("Withdrawal Successful")
#         print(f"New Balance:{balance}")
#  elif choice==2:
#     deposit=int(input("Enter Amount to Deposit"))
#     balance=balance+deposit
#     print("Deposit Successful")
#     print(f"New Balance:{balance}")
#  elif choice==3:
#     print(f"Current Balance:{balance}")
#  elif choice==4:
#     print("Thank You for Banking with Us")
#     running=False
#  else:
#     print("Invalid Choice")

# try:
#     num = int(input("Enter a number: "))
#     result = 100 / num
#     print("Result:", result)
# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")
# except ValueError:
#     print("Error: Invalid input. Please enter a valid number.")


# try:
#     num = int(input("Enter a number: "))
#     result=100 / num
#     print("Result:", result)
# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")
# except ValueError:
#     print("Error: Invalid input. Please enter a valid number.")
# except NameError:
#     print("Variable is not defined. Please check your code.")
# finally:
#     print("Execution completed.")



#Swapping 2 numbers
# A=10
# B=20

# temp=A
# A=B
# B=temp

# print("After Swapping A=",A)
# print("After Swapping B=",B)


#Greatest of 3 numbers
# A=10
# B=20
# C=11

# if A>B and A>C:
#     print("A is the Greatest number")
# elif B>A and B>C:
#     print("B is the Greatest number")
# else:
#     print("C is the Greatest number")

#Temperature Conversion
# x=int(input("Enter Temprature in Fahrenheit: "))

# Celcius=(x-32)*5/9
# print("Temprature in Celcius:",Celcius)