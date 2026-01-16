class BankAccount:
    def __init__(self, account_name, account_number, balance=0):
        self.account_name = account_name
        self.account_number = account_number
        self.balance = balance
        self.transactions = []

    def _add_transaction(self, txn_type, amount, note=""):
        self.transactions.append({
            "type": txn_type,
            "amount": amount,
            "note": note
        })
    
    def show_transaction(self):
        if not self.transactions:
            print("No transaction yet")
            return
        print(f"Transaction history for {self.account_name}:")
        for txn in self.transactions:
            print(f"{txn['type']} | #{txn["amount"]} | {txn["note"]} ")
   
    def deposit(self, amount):
        if amount <= 0:
            print(f"{amount} is too low")
            return
        else:
            self.balance += amount
            self._add_transaction("DEPOSIT", amount)
            print(f"Deposited {amount}. New balance: {self.balance}")
            return True

    def withdraw(self, amount):
        if amount <= 0:
            print(f"withdraw amount must be positive")
            return
        if self.balance < amount:
            print(f"Your balance is too low")
            return
        else:
            self.balance -= amount
            self._add_transaction("WITHDRAW", amount)
            print(f"Withdrew {amount}. New balance: {self.balance}")

    def transfer_to(self, target_acc, amount):
        if amount <= 0:
            print("Amount must be positive")
            return False
        if self.balance < amount:
            print("Your balance is low")
            return False
        
        self.balance -= amount
        target_acc.balance += amount

        self._add_transaction(
            "TRANSFER_OUT",
            amount,
            f"To {target_acc.account_name}"
        )

        target_acc._add_transaction(
            "TRANSFER_IN",
            amount,
            f"From {self.account_name}"
        )
        
        print(f"Transferred #{amount} from {self.account_name} to {target_acc.account_name} was successful")
        return True
    

    def show_balance(self):
        print("Your balance is: ")
        return self.balance
    
class Bank():
    def __init__(self, name):
         self.name = name
         self.accounts = []
         self.next_account_number = 1001
         
    def create_account(self, name, initial_balance):
        account = BankAccount(
            name, 
            self.next_account_number,
            initial_balance
            )
        self.accounts.append(account)
        self.next_account_number += 1
        return account 
             
    def find_account(self, account_number):
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        else:
            return None
    def deposit_money(self, account_number, amount):
            account = self.find_account(account_number)
            if account:
                account.deposit(amount)
                return
            else:
                print("Account not found")
            
    def withdraw(self, account_number, amount):
            account = self.find_account(account_number)
            if account:
                 account.withdraw(amount)
            else:
                print("Account not found")
            
    def transfer(self, from_acc, to_acc, amount):
        from_acc = self.find_account(from_acc)
        to_acc = self.find_account(to_acc)
        
        if not from_acc or not to_acc:
            print("one of the account not seen")
            return
        
        if from_acc.account_number == to_acc.account_number:
            print("You cannot transfer to the same account")
            return
        
        success = from_acc.transfer_to(to_acc, amount)
        if success:
            print("Transfer completed successfully")

            
    def show_account_details(self, account_number):
         account = self.find_account(account_number)
         if account:
              
             print(f"Account name is {account.account_name}")
             print(f"Account number is {account_number}")
             print(f"Your account balance is {account.balance}")
         else:
             print("Account not found")

        
               
         
bank = Bank("ZENITH")
acc1 = bank.create_account("Duduyemi", 1000)
acc2 = bank.create_account("Timi", 2000)


bank.deposit_money(acc1.account_number, 300)
#bank.withdraw(acc1.account_number, 200)
#bank.deposit_money(acc2.account_number, 500)
bank.withdraw(acc2.account_number, 1000)
bank.transfer(acc1.account_number, acc2.account_number, 500)

bank.show_account_details(acc1.account_number)
acc1.show_transaction()
acc2.show_transaction()

