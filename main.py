"""Console entry point for BankEase."""

from __future__ import annotations

from bankease.bank import Bank
from bankease.exceptions import BankEaseError


def read_required(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Please enter a value.")


def read_amount(prompt: str) -> float:
    while True:
        try:
            return float(read_required(prompt))
        except ValueError:
            print("Please enter a valid amount.")


def pause() -> None:
    input("\nPress Enter to continue...")


def main() -> None:
    bank = Bank()
    while True:
        print("\n==================================")
        print("             BANKEASE")
        print("     Banking Management System")
        print("==================================")
        print("1. Register")
        print("2. Login")
        print("3. Admin Login")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                register(bank)
            elif choice == "2":
                customer_login(bank)
            elif choice == "3":
                admin_login(bank)
            elif choice == "4":
                print("Thank you for using BankEase.")
                break
            else:
                print("Invalid option.")
        except (BankEaseError, ValueError) as error:
            print(f"Error: {error}")
            pause()


def register(bank: Bank) -> None:
    print("\n--- Register New Account ---")
    name = read_required("Name: ")
    phone = read_required("Phone: ")
    email = read_required("Email: ")
    password = read_required("Password: ")
    account_type = read_required("Account type (Savings/Current): ")
    opening_balance = read_amount("Opening balance: ")
    customer = bank.register_customer(name, phone, email, password, account_type, opening_balance)
    print("\nAccount created successfully.")
    print(f"Customer ID: {customer.customer_id}")
    print(f"Account Number: {customer.account.account_number}")
    pause()


def customer_login(bank: Bank) -> None:
    print("\n--- Customer Login ---")
    account_number = read_required("Account number: ")
    password = read_required("Password: ")
    customer = bank.customer_login(account_number, password)
    customer_dashboard(bank, customer.account.account_number)


def customer_dashboard(bank: Bank, account_number: str) -> None:
    while True:
        customer = bank.find_customer(account_number)
        print("\n==================================")
        print(f"Welcome, {customer.name}")
        print("==================================")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Transfer Money")
        print("4. Check Balance")
        print("5. Transaction History")
        print("6. Change Password")
        print("7. Close Account")
        print("8. Logout")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                amount = read_amount("Amount to deposit: ")
                customer.account.deposit(amount)
                bank.save()
                print("Deposit successful.")
            elif choice == "2":
                amount = read_amount("Amount to withdraw: ")
                customer.account.withdraw(amount)
                bank.save()
                print("Withdrawal successful.")
            elif choice == "3":
                receiver = read_required("Receiver account number: ")
                amount = read_amount("Amount to transfer: ")
                bank.transfer(account_number, receiver, amount)
                print("Transfer successful.")
            elif choice == "4":
                interest = customer.account.calculate_interest()
                print(f"Balance: Rs. {customer.account.get_balance():.2f}")
                print(f"Interest estimate: Rs. {interest:.2f}")
            elif choice == "5":
                show_transactions(customer.account.transactions)
            elif choice == "6":
                old_password = read_required("Old password: ")
                new_password = read_required("New password: ")
                if customer.change_password(old_password, new_password):
                    bank.save()
                    print("Password changed.")
                else:
                    print("Old password is incorrect.")
            elif choice == "7":
                password = read_required("Confirm password: ")
                bank.close_account(account_number, password)
                print("Account closed.")
                pause()
                return
            elif choice == "8":
                return
            else:
                print("Invalid option.")
        except BankEaseError as error:
            print(f"Error: {error}")
        pause()


def admin_login(bank: Bank) -> None:
    print("\n--- Admin Login ---")
    username = read_required("Username: ")
    password = read_required("Password: ")
    bank.admin_login(username, password)
    admin_dashboard(bank)


def admin_dashboard(bank: Bank) -> None:
    while True:
        print("\n==================================")
        print("Admin Dashboard")
        print("==================================")
        print("1. View Customers")
        print("2. Search Customer")
        print("3. Delete Customer")
        print("4. Freeze Account")
        print("5. Unfreeze Account")
        print("6. View Total Bank Balance")
        print("7. View All Transactions")
        print("8. Logout")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                show_customers(bank)
            elif choice == "2":
                account_number = read_required("Account number: ")
                print(bank.find_customer(account_number).display_details())
            elif choice == "3":
                account_number = read_required("Account number: ")
                bank.delete_customer(account_number)
                print("Customer deleted.")
            elif choice == "4":
                account_number = read_required("Account number: ")
                bank.freeze_account(account_number, True)
                print("Account frozen.")
            elif choice == "5":
                account_number = read_required("Account number: ")
                bank.freeze_account(account_number, False)
                print("Account unfrozen.")
            elif choice == "6":
                print(f"Total bank balance: Rs. {bank.total_balance():.2f}")
            elif choice == "7":
                show_transactions(bank.all_transactions())
            elif choice == "8":
                return
            else:
                print("Invalid option.")
        except BankEaseError as error:
            print(f"Error: {error}")
        pause()


def show_customers(bank: Bank) -> None:
    if not bank.customers:
        print("No customers found.")
        return
    for customer in bank.customers.values():
        print(customer.display_details())


def show_transactions(transactions) -> None:
    if not transactions:
        print("No transactions found.")
        return
    for transaction in transactions:
        print(transaction.display())


if __name__ == "__main__":
    main()
