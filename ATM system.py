#ATM SYSTEM
class BankAccount:
    def __init__(self,acc_holder,balance):
        self.acc_holder = acc_holder
        self.balance = balance

    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited Rs{amount}, Current balance: Rs{self.balance}")
        else:
            print("Deposite valid amount.")

    def withdraw(self,amount):
        if amount > 0:
            if self.balance >= amount:
                self.balance -= amount
                print(f"Withdrawal Successful, Current balance: Rs{self.balance}")
            else:
                print(f"Insufficiant funds, Current balance: Rs{self.balance}")      
        else:
            print("Deposite valid amount.")

    def check_bal(self):
        print(f"Current Balance: Rs{self.balance}")

def main():
        
    acc = BankAccount("name",1000)

    while True:
        print()
        print("======ATM SYSTEM======")
        print("1.Create Account")
        print("2.Deposit Money")
        print("3.Withdraw Money")
        print("4.Check Balance")
        print("5.Exit") 

        choice = int(input("Choose an option: "))
        if choice == 1 :
            print("For creating account...")
            name = input("Enter your name: ")
            add = input("Enter Your address:")
            bal = input("Account fees is Rs 1000 for adding balance in your account.")
            print("-ACCOUNT CREATED SUCCESSFULLY-")
            
        elif choice == 2 :
            amount = float(input("Enter Amount to Deposit: Rs."))
            acc.deposit(amount)
        elif choice == 3 :
            amount = float(input("Enter Amount to Withdraw: Rs."))
            acc.withdraw(amount)
        elif choice == 4 :
            print("Checking Balance")
            acc.check_bal()
        elif choice == 5 :
            print("Thank you for the visit, have a good day !!")
            break
        else :
            print("Invalid option, Please try again.")


main()
