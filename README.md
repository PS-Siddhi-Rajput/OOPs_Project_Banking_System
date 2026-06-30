# BankEase - Python OOP Banking Management System

BankEase is a console-based banking management system created in Python. It was built from the project notes in `notes.md` and demonstrates the main Object-Oriented Programming concepts used in a real banking workflow.

The project supports customer account creation, login, deposits, withdrawals, transfers, transaction history, password changes, account closing, and admin account management.

## How To Run

Open a terminal in this project folder and run:

```bash
python main.py
```

Default admin login:

```text
Username: admin
Password: admin123
```

When customers register, the program generates their account number automatically. The account number is needed for future login and transfers.

## Main Features

- Register a new customer account
- Login as a customer
- Login as an admin
- Create Savings or Current accounts
- Deposit money
- Withdraw money
- Transfer money between accounts
- View account balance
- View transaction history
- Change customer password
- Close customer account
- View, search, delete, freeze, and unfreeze accounts as admin
- View total bank balance as admin
- Save customer and transaction data in a JSON file

## Project Structure

```text
OOps Project/
  main.py
  README.md
  notes.md
  bankease/
    __init__.py
    accounts.py
    bank.py
    exceptions.py
    people.py
    security.py
    storage.py
    transactions.py
  data/
    bankease.json
```

The `data/bankease.json` file is created automatically after the first save operation.

## What Each File Contains

### `main.py`

This is the starting point of the application. It contains the console menus and connects the user input to the banking system.

It includes:

- Main welcome menu
- Customer registration screen
- Customer login
- Customer dashboard
- Admin login
- Admin dashboard
- Input validation helper functions
- Display functions for customers and transactions

Run this file to start the project.

### `bankease/__init__.py`

This file marks `bankease` as a Python package. It allows files such as `main.py` to import classes from the `bankease` folder.

### `bankease/accounts.py`

This file contains the account class hierarchy.

Classes included:

- `Account`
- `SavingsAccount`
- `CurrentAccount`

Important responsibilities:

- Store account number, balance, frozen status, and transactions
- Deposit money
- Withdraw money
- Transfer money out
- Receive transferred money
- Calculate interest
- Convert account data to and from dictionaries for file storage

OOP concepts shown:

- Abstraction using the abstract `Account` class
- Inheritance with `SavingsAccount` and `CurrentAccount`
- Polymorphism because both child classes implement `withdraw()` and `calculate_interest()` differently
- Encapsulation because balance changes happen through methods instead of direct menu logic

Savings account rules:

- No overdraft allowed
- Withdrawal limit is Rs. 50000
- Interest rate is 4%

Current account rules:

- Overdraft is allowed up to Rs. 25000
- Interest is 0%

### `bankease/bank.py`

This is the main service class of the project. It controls the complete banking system.

Class included:

- `Bank`

Important responsibilities:

- Register customers
- Generate account numbers
- Login customers
- Login admin
- Search customers by account number
- Transfer money between accounts
- Delete customers
- Freeze and unfreeze accounts
- Close customer accounts
- Calculate total bank balance
- Collect all transactions
- Save and load data using `FileManager`

This file acts like the central manager between customers, accounts, transactions, and storage.

### `bankease/people.py`

This file contains the person-related classes.

Classes included:

- `Person`
- `Customer`
- `Admin`

Important responsibilities:

- Store common person details such as name, phone, and email
- Store customer account details
- Check customer passwords
- Change customer passwords
- Store admin login details
- Display formatted customer/admin details
- Convert customer/admin data to and from dictionaries for storage

OOP concepts shown:

- Abstraction using the abstract `Person` class
- Inheritance because `Customer` and `Admin` inherit from `Person`
- Encapsulation because password checking is handled through methods

### `bankease/transactions.py`

This file contains the transaction model.

Class included:

- `Transaction`

Important responsibilities:

- Store transaction ID
- Store transaction type
- Store transaction amount
- Store timestamp
- Store balance after transaction
- Store transaction notes
- Display transaction details
- Convert transaction data to and from dictionaries for storage

Every deposit, withdrawal, and transfer creates a transaction record.

### `bankease/security.py`

This file handles password security.

Functions included:

- `hash_password()`
- `verify_password()`

Important responsibilities:

- Hash passwords before saving them
- Use a random salt for each password
- Verify login passwords securely
- Avoid storing plain text passwords

The project uses Python's `hashlib.pbkdf2_hmac()` for password hashing.

### `bankease/storage.py`

This file handles file storage.

Class included:

- `FileManager`

Important responsibilities:

- Load saved data from `data/bankease.json`
- Save bank, admin, customer, account, and transaction data into JSON
- Create the `data` folder automatically when needed

This is the file handling part of the project.

### `bankease/exceptions.py`

This file contains custom exception classes used across the project.

Exceptions included:

- `BankEaseError`
- `InvalidAmountError`
- `InsufficientBalanceError`
- `AccountNotFoundError`
- `DuplicateAccountError`
- `InvalidLoginError`
- `FrozenAccountError`
- `TransferToSelfError`

These exceptions make error handling cleaner and easier to understand.

### `notes.md`

This is the original project documentation/requirement file. It describes the banking system idea, workflows, classes, features, OOP concepts, and possible future upgrades.

## OOP Concepts Used In This Project

### Classes and Objects

The project is divided into classes such as:

- `Bank`
- `Customer`
- `Admin`
- `Account`
- `SavingsAccount`
- `CurrentAccount`
- `Transaction`
- `FileManager`

Objects are created from these classes during registration, login, transactions, and file loading.

### Encapsulation

Important data is managed through methods:

- Account balance is changed using `deposit()`, `withdraw()`, and `transfer_out()`
- Passwords are checked using `check_password()`
- Passwords are changed using `change_password()`
- Data is saved using `save()`

This keeps the code organized and prevents random parts of the program from changing sensitive values directly.

### Inheritance

The project uses two inheritance chains:

```text
Person
  Customer
  Admin
```

```text
Account
  SavingsAccount
  CurrentAccount
```

### Polymorphism

`SavingsAccount` and `CurrentAccount` both have `withdraw()` and `calculate_interest()` methods, but the behavior is different.

Examples:

- Savings accounts do not allow overdraft
- Current accounts allow overdraft
- Savings accounts calculate 4% interest
- Current accounts return 0% interest

### Abstraction

`Person` and `Account` are abstract base classes. They define common structure and force child classes to implement required behavior.

### Exception Handling

The project uses custom exceptions for cases such as:

- Wrong login details
- Invalid amount
- Insufficient balance
- Missing account
- Frozen account
- Transfer to the same account

## Data Storage

The program stores data in:

```text
data/bankease.json
```

The JSON file stores:

- Bank name
- Admin details
- Customer details
- Account details
- Transaction history

If the file does not exist, the program starts with an empty bank and creates the file when data is saved.

## Customer Workflow

```text
Register
Login
Deposit / Withdraw / Transfer
Check Balance
View Transactions
Change Password
Logout or Close Account
```

## Admin Workflow

```text
Admin Login
View Customers
Search Customer
Delete Customer
Freeze / Unfreeze Account
View Total Bank Balance
View All Transactions
Logout
```

## Future Enhancements

- Add ATM PIN authentication
- Add fixed deposits
- Add loan eligibility checker
- Add monthly statement generation
- Add email or SMS notification simulation
- Add GUI using Tkinter, PyQt, or another Python GUI library
- Add database support using SQLite or MySQL
- Add unit tests
