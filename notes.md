# 🏦 BankEase - Banking Management System

### Object-Oriented Programming (OOP) Project Documentation

---

# 📌 Project Overview

## Project Name

**BankEase – Banking Management System**

## Objective

Develop a console-based banking application that demonstrates all core Object-Oriented Programming (OOP) concepts while simulating the operations of a real banking system.

The application should allow customers to:

* Register a bank account
* Login securely
* Deposit money
* Withdraw money
* Transfer funds
* View account details
* View transaction history
* Change password
* Close account

An administrator should also be able to manage all customer accounts.

---

# 🎯 Learning Objectives

By completing this project, you will gain experience with:

* Classes & Objects
* Encapsulation
* Inheritance
* Polymorphism
* Abstraction
* Exception Handling
* Collections Framework
* File Handling / Database
* Clean Code Architecture

---

# 💻 Tech Stack

## Language

* Java (Recommended)

## Concepts Used

* OOP
* Java Collections
* Exception Handling
* File Handling
* Date & Time API

## Optional Upgrades

* JDBC
* MySQL
* JavaFX / Swing
* Spring Boot REST API

---

# 📁 Project Structure

```
BankManagementSystem/

│
├── Main.java
├── Bank.java
├── Person.java
├── Customer.java
├── Admin.java
├── Account.java
├── SavingsAccount.java
├── CurrentAccount.java
├── Transaction.java
├── LoginManager.java
├── Database.java
├── FileManager.java
├── Utils.java
├── CustomExceptions.java
└── README.md
```

---

# 🏗️ System Workflow

```
                Start

                  │

          Welcome Screen

                  │

    ┌─────────────┼─────────────┐
    │             │             │

 Register      Login      Admin Login

    │             │             │

Create        Authenticate    Authenticate

Account            │               │

    │         User Dashboard    Admin Dashboard

    │             │               │

    └─────────────┴───────────────┘

                  │

                Exit
```

---

# 👤 User Workflow

```
Register

↓

Login

↓

Dashboard

↓

Deposit Money

↓

Withdraw Money

↓

Transfer Money

↓

View Balance

↓

View Transactions

↓

Change Password

↓

Logout
```

---

# 👨‍💼 Admin Workflow

```
Admin Login

↓

View Customers

↓

Search Customer

↓

Delete Customer

↓

Freeze Account

↓

View Total Bank Balance

↓

View Transactions

↓

Logout
```

---

# 🚀 Features

## Customer Features

* Register new account
* Secure Login
* Deposit Money
* Withdraw Money
* Transfer Funds
* Check Balance
* Transaction History
* Change Password
* Close Account

---

## Admin Features

* View all customers
* Search customer
* Delete customer
* Freeze account
* View all transactions
* View total bank balance

---

# 📚 Class Diagram

```
                    Person (Abstract)

                      ▲
        ┌─────────────┴─────────────┐
        │                           │

    Customer                    Admin

        │

        │ owns

        ▼

             Account (Abstract)

            ▲                ▲

     SavingsAccount     CurrentAccount

                │

                │ creates

                ▼

           Transaction

                ▲

                │

               Bank
```

---

# 📦 Classes

## Person (Abstract)

Attributes

* name
* phone
* email

Methods

* displayDetails()

---

## Customer

Attributes

* customerId
* account
* password

Methods

* login()
* logout()
* changePassword()

---

## Admin

Methods

* viewCustomers()
* deleteCustomer()
* freezeAccount()

---

## Account (Abstract)

Attributes

* accountNumber
* balance
* accountType

Methods

* deposit()
* withdraw()
* transfer()
* getBalance()
* calculateInterest()

---

## SavingsAccount

Extra Features

* Interest calculation
* Withdrawal limit

---

## CurrentAccount

Extra Features

* Overdraft facility

---

## Transaction

Attributes

* transactionId
* type
* amount
* timestamp
* balanceAfterTransaction

Methods

* displayTransaction()

---

## Bank

Responsibilities

* Manage customers
* Manage accounts
* Store transactions
* Generate account numbers

---

# 🧠 OOP Concepts Used

---

## 1. Classes & Objects

### Classes

```
Customer
Account
Bank
Admin
Transaction
```

### Objects

```java
Customer customer = new Customer();

SavingsAccount account = new SavingsAccount();

Transaction transaction = new Transaction();
```

---

## 2. Encapsulation

Sensitive information should remain private.

Example

```java
private double balance;

private String password;
```

Access only through methods.

```java
deposit();

withdraw();

getBalance();

changePassword();
```

Advantages

* Data security
* Prevent unauthorized modifications
* Better maintainability

---

## 3. Inheritance

```
Person

▲

├── Customer

└── Admin
```

Both inherit

* name
* phone
* email

---

Another inheritance hierarchy

```
Account

▲

├── SavingsAccount

└── CurrentAccount
```

---

## 4. Polymorphism

Same function

```
withdraw()
```

Different implementations

Savings Account

```
No overdraft
```

Current Account

```
Overdraft allowed
```

Another example

```
calculateInterest()
```

Savings

```
4%
```

Current

```
0%
```

---

## 5. Abstraction

```
abstract class Account
```

Contains

```java
abstract void withdraw();

abstract double calculateInterest();
```

Each subclass must implement these methods.

---

# 🔗 Relationships

## Association

```
Customer ↔ Account
```

---

## Aggregation

```
Bank

contains

Customers
```

---

## Composition

```
Account

contains

Transactions
```

Deleting an account also removes its transactions.

---

# 🗄️ Data Structures

```
HashMap<String, Customer>

Key

↓

Account Number
```

Transactions

```
ArrayList<Transaction>
```

---

# ⚠️ Exception Handling

Handle

* Invalid Login
* Wrong Password
* Negative Deposit
* Insufficient Balance
* Account Not Found
* Duplicate Account
* Transfer to Self
* Empty Input
* Invalid Amount

---

# 🔄 Transaction Flow

Deposit

```
Enter Amount

↓

Validate Amount

↓

Update Balance

↓

Store Transaction

↓

Success
```

Withdraw

```
Enter Amount

↓

Check Balance

↓

Withdraw

↓

Store Transaction

↓

Success
```

Transfer

```
Sender

↓

Receiver Exists?

↓

Balance Available?

↓

Debit Sender

↓

Credit Receiver

↓

Create Two Transactions

↓

Success
```

---

# 💾 Data Storage

## Version 1

Collections

```
HashMap

ArrayList
```

---

## Version 2

File Handling

```
customers.txt

transactions.txt
```

---

## Version 3

Database

Tables

```
Customer

Account

Transaction

Admin
```

---

# 📈 Future Enhancements

* ATM PIN Authentication
* Fixed Deposits
* Loan Eligibility Checker
* Interest Calculator
* Email Notifications
* SMS Alerts
* Monthly Statements (PDF)
* QR Code Payments
* UPI Simulation
* Card Management
* Multi-bank Support
* GUI using JavaFX
* REST API using Spring Boot
* MySQL Integration

---

# 📋 Sample Menu

```
==================================

        BANKEASE

 Banking Management System

==================================

1. Register

2. Login

3. Admin Login

4. Exit

==================================
```

---

## Customer Dashboard

```
==================================

Welcome, Siddhi

==================================

1. Deposit Money

2. Withdraw Money

3. Transfer Money

4. Check Balance

5. Transaction History

6. Change Password

7. Logout

==================================
```

---

# 🌟 Project Highlights

✔ Uses all four pillars of Object-Oriented Programming

✔ Modular architecture

✔ Easy to extend

✔ Real-world banking workflow

✔ Beginner-friendly

✔ Excellent for college projects

✔ Strong resume project

✔ Common interview discussion topic

---

# 📚 Concepts Covered

* Classes & Objects
* Constructors
* Encapsulation
* Inheritance
* Polymorphism
* Abstraction
* Method Overriding
* Method Overloading (Optional)
* Interfaces (Optional Enhancement)
* Collections
* Exception Handling
* File Handling
* Clean Code Practices

---

# 🎯 End Goal

Build a fully functional banking application that not only performs essential banking operations but also serves as a practical demonstration of professional object-oriented software design. The project should be modular, maintainable, secure, and easy to extend with advanced features such as databases, graphical interfaces, and REST APIs.
