class BankAccount:
    def __init__(self, name, account_number, password, balance=0):
        self.name = name
        self.account_number = account_number
        self.password = password
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited ₹{amount}")
            print(f"✅ Deposited ₹{amount}")
        else:
            print("❌ Invalid amount")

    def withdraw(self, amount):
        if amount > self.balance:
            print("❌ Insufficient balance")
        elif amount <= 0:
            print("❌ Invalid amount")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawn ₹{amount}")
            print(f"✅ Withdrawn ₹{amount}")

    def check_balance(self):
        print(f"💰 Current Balance: ₹{self.balance}")

    def show_transactions(self):
        print("\n📜 Transaction History:")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for t in self.transactions:
                print("-", t)


# Store accounts
accounts = {}

def create_account():
    name = input("Enter your name: ")
    acc_no = input("Enter account number: ")
    password = input("Set password: ")

    if acc_no in accounts:
        print("❌ Account already exists!")
    else:
        accounts[acc_no] = BankAccount(name, acc_no, password)
        print("✅ Account created successfully!")


def login():
    acc_no = input("Enter account number: ")
    password = input("Enter password: ")

    if acc_no in accounts and accounts[acc_no].password == password:
        print(f"✅ Welcome {accounts[acc_no].name}")
        return accounts[acc_no]
    else:
        print("❌ Invalid account number or password")
        return None


def delete_account(user):
    confirm = input("⚠️ Are you sure? (yes/no): ")
    if confirm.lower() == "yes":
        del accounts[user.account_number]
        print("✅ Account deleted successfully")
        return True
    return False


def main():
    while True:
        print("\n--- BANK MENU ---")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            create_account()

        elif choice == '2':
            user = login()
            if user:
                while True:
                    print("\n--- ACCOUNT MENU ---")
                    print("1. Deposit")
                    print("2. Withdraw")
                    print("3. Check Balance")
                    print("4. Transaction History")
                    print("5. Delete Account")
                    print("6. Logout")

                    ch = input("Enter choice: ")

                    if ch == '1':
                        amt = float(input("Enter amount: "))
                        user.deposit(amt)

                    elif ch == '2':
                        amt = float(input("Enter amount: "))
                        user.withdraw(amt)

                    elif ch == '3':
                        user.check_balance()

                    elif ch == '4':
                        user.show_transactions()

                    elif ch == '5':
                        if delete_account(user):
                            break

                    elif ch == '6':
                        break

                    else:
                        print("❌ Invalid choice")

        elif choice == '3':
            print("👋 Thank you!")
            break

        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    main()