import random

print("Welcome to Rock, Paper, Scissors!")
print("Winning Rules:)")
print("Rock vs Paper -> Paper Wins")
print("Rock vs Scissors -> Rock Wins")
print("Paper vs Scissors -> Scissors Wins")

while True:
 print("Enter choice \n 1. Rock \n 2. Paper \n 3. Scissors \n 4. Exit")


 choice=int(input("Enter your choice: "))
 print("User choice: ",choice)

 comp_choice=random.randint(1,3)
 print("Computer choice: ",comp_choice)

 if choice==comp_choice:
    print("It's a tie!")
    
 elif choice==1 and comp_choice==2:
    print("Computer wins!")
    
 elif choice==1 and comp_choice==3:
    print("User wins!")
    
 elif choice==2 and comp_choice==1:
    print("User wins!")
    
 elif choice==2 and comp_choice==3:
    print("Computer wins!")
    
 elif choice==3 and comp_choice==1:
    print("Computer wins!")
    
 elif choice==3 and comp_choice==2:
    print("User wins!")
    
 elif choice==4:
    print("Thanks for playing!")
    break
else:
   print("Invalid input! Please enter a valid choice.")
  