# Personal Expense Tracker Project

expensesList = [] #list of expenses in form of dictionary
print(" Welcome to Expense Tracker : SAVE MONEY")

while True :
    print("====MENU====\n" \
          "1. Add Expense\n" \
          "2. View All Expense\n" \
          "3. View Total Spents\n" \
          "4. Exit")
    
    choice = int(input("Please enter your choice : "))
#1. Add Expenses
    if(choice == 1):
        date = input("Enter the date :")
        category = input("Which type of expense it is (Food,Travel,Make up,Stationary,etc):")
        description = input("Specifically spent on : ")
        amount = float(input("Enter the amount :"))

        expense = {
           "date" :  date,
           "category" : category ,
           "description" : description ,
           "amount" : amount
        }
        expensesList.append(expense)
        print("Done !  Expense is added successfully ...")

#2. View Expenses
    elif(choice == 2):
        if(len(expensesList)==0):
            print("No expense is added till now.\n")
        else:
            print("--Here we go >  The list is below ::--")
            count = 1
            for eachspnt in expensesList :
                print(f"{count}. --> {eachspnt["date"]},--{eachspnt["category"]},--{eachspnt["description"]},---{eachspnt["amount"]}")
                count+=1

#3. Total Spending
    elif(choice == 3):
        total = 0 
        for eachspent in expensesList :
            total += eachspent["amount"]

        print("\nYour Total Spending : ",total)

#4. Exit
    elif(choice == 4):
      print("Thank you for visiting us . Keep the tracking of your all expenses...")
      break 
    
    else :
        print("Invalid choice , Enter again >>>")

print("CODE EXECUTION SUCCESFUL !!!!")