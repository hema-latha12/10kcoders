
# ============================================================
# PROJECT: BANK MANAGEMENT SYSTEM
# TECHNOLOGY: PYTHON OOPS + MYSQL PDBC
# ============================================================

import mysql.connector
from mysql.connector import Error
from decimal import Decimal, InvalidOperation


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD"
}


# ============================================================
# DATABASE SETUP
# ============================================================

def create_database():

    connection = None
    cursor = None

    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()

        cursor.execute("""
            CREATE DATABASE IF NOT EXISTS bank_db
        """)

        cursor.execute("USE bank_db")

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS accounts (
                account_number INT AUTO_INCREMENT PRIMARY KEY,
                customer_name VARCHAR(100) NOT NULL,
                balance DECIMAL(15,2) NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                CHECK(balance >= 0)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                transaction_id INT AUTO_INCREMENT PRIMARY KEY,
                account_number INT NOT NULL,
                transaction_type VARCHAR(30) NOT NULL,
                amount DECIMAL(15,2) NOT NULL,
                transaction_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                balance_after DECIMAL(15,2) NOT NULL,
                FOREIGN KEY(account_number)
                    REFERENCES accounts(account_number),
                CHECK(amount > 0),
                CHECK(balance_after >= 0)
            )
        """)

        connection.commit()

        print("Bank Database Created Successfully!")

    except Error as e:

        if connection:
            connection.rollback()

        print("Database Setup Error:", e)

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# ============================================================
# DATABASE CONNECTION CLASS
# ============================================================

class Database:

    def __init__(self):
        self.connection = None
        self.cursor = None

    def connect(self):

        self.connection = mysql.connector.connect(
            **DB_CONFIG,
            database="bank_db"
        )

        self.cursor = self.connection.cursor(dictionary=True)

    def close(self):

        if self.cursor:
            self.cursor.close()

        if self.connection and self.connection.is_connected():
            self.connection.close()


# ============================================================
# CUSTOM EXCEPTIONS
# ============================================================

class InsufficientBalanceError(Exception):
    pass


class InvalidAmountError(Exception):
    pass


class AccountNotFoundError(Exception):
    pass


# ============================================================
# BANK ACCOUNT CLASS
# ============================================================

class BankAccount:

    INTEREST_RATE = Decimal("5.00")

    def __init__(self, customer_name, initial_deposit):

        if not customer_name.strip():
            raise ValueError("Customer name cannot be empty!")

        self.__customer_name = customer_name
        self.__initial_deposit = Decimal(str(initial_deposit))

        if self.__initial_deposit <= 0:
            raise InvalidAmountError(
                "Initial deposit must be greater than zero!"
            )

        self.__account_number = None

    # --------------------------------------------------------
    # CREATE ACCOUNT
    # --------------------------------------------------------

    def create_account(self):

        db = Database()

        try:

            db.connect()
            db.connection.start_transaction()

            db.cursor.execute("""
                INSERT INTO accounts(customer_name, balance)
                VALUES(%s, %s)
            """, (
                self.__customer_name,
                self.__initial_deposit
            ))

            self.__account_number = db.cursor.lastrowid

            db.cursor.execute("""
                INSERT INTO transactions
                (account_number, transaction_type, amount, balance_after)
                VALUES(%s, %s, %s, %s)
            """, (
                self.__account_number,
                "INITIAL DEPOSIT",
                self.__initial_deposit,
                self.__initial_deposit
            ))

            db.connection.commit()

            print("\nAccount Created Successfully!")
            print("Account Number:", self.__account_number)
            print("Customer Name:", self.__customer_name)
            print("Initial Balance:", self.__initial_deposit)

        except Error as e:

            if db.connection:
                db.connection.rollback()

            print("Account Creation Error:", e)

        finally:
            db.close()

    # --------------------------------------------------------
    # BALANCE ENQUIRY
    # --------------------------------------------------------

    @staticmethod
    def check_balance(account_number):

        db = Database()

        try:

            db.connect()

            db.cursor.execute("""
                SELECT account_number, customer_name, balance
                FROM accounts
                WHERE account_number=%s
            """, (account_number,))

            account = db.cursor.fetchone()

            if account:

                print("\nACCOUNT DETAILS")
                print("Account Number:", account["account_number"])
                print("Customer Name:", account["customer_name"])
                print("Current Balance:", account["balance"])

            else:

                raise AccountNotFoundError("Account Not Found!")

        except (Error, AccountNotFoundError) as e:

            print("Error:", e)

        finally:
            db.close()

    # --------------------------------------------------------
    # DEPOSIT MONEY
    # --------------------------------------------------------

    @staticmethod
    def deposit(account_number, amount):

        amount = Decimal(str(amount))

        if amount <= 0:
            raise InvalidAmountError(
                "Deposit amount must be greater than zero!"
            )

        db = Database()

        try:

            db.connect()
            db.connection.start_transaction()

            db.cursor.execute("""
                SELECT balance FROM accounts
                WHERE account_number=%s
                FOR UPDATE
            """, (account_number,))

            account = db.cursor.fetchone()

            if not account:
                raise AccountNotFoundError("Account Not Found!")

            new_balance = account["balance"] + amount

            db.cursor.execute("""
                UPDATE accounts
                SET balance=%s
                WHERE account_number=%s
            """, (new_balance, account_number))

            db.cursor.execute("""
                INSERT INTO transactions
                (account_number, transaction_type, amount, balance_after)
                VALUES(%s, %s, %s, %s)
            """, (
                account_number,
                "DEPOSIT",
                amount,
                new_balance
            ))

            db.connection.commit()

            print("\nAmount Deposited Successfully!")
            print("Deposited Amount:", amount)
            print("Available Balance:", new_balance)

        except (Error, AccountNotFoundError) as e:

            if db.connection:
                db.connection.rollback()

            print("Deposit Error:", e)

        finally:
            db.close()

    # --------------------------------------------------------
    # WITHDRAW MONEY
    # --------------------------------------------------------

    @staticmethod
    def withdraw(account_number, amount):

        amount = Decimal(str(amount))

        if amount <= 0:
            raise InvalidAmountError(
                "Withdrawal amount must be greater than zero!"
            )

        db = Database()

        try:

            db.connect()
            db.connection.start_transaction()

            db.cursor.execute("""
                SELECT balance FROM accounts
                WHERE account_number=%s
                FOR UPDATE
            """, (account_number,))

            account = db.cursor.fetchone()

            if not account:
                raise AccountNotFoundError("Account Not Found!")

            current_balance = account["balance"]

            if amount > current_balance:
                raise InsufficientBalanceError(
                    "Insufficient Balance!"
                )

            new_balance = current_balance - amount

            db.cursor.execute("""
                UPDATE accounts
                SET balance=%s
                WHERE account_number=%s
            """, (new_balance, account_number))

            db.cursor.execute("""
                INSERT INTO transactions
                (account_number, transaction_type, amount, balance_after)
                VALUES(%s, %s, %s, %s)
            """, (
                account_number,
                "WITHDRAWAL",
                amount,
                new_balance
            ))

            db.connection.commit()

            print("\nWithdrawal Successful!")
            print("Withdrawn Amount:", amount)
            print("Available Balance:", new_balance)

        except (
            Error,
            AccountNotFoundError,
            InsufficientBalanceError
        ) as e:

            if db.connection:
                db.connection.rollback()

            print("Withdrawal Error:", e)

        finally:
            db.close()

    # --------------------------------------------------------
    # SIMPLE INTEREST CALCULATION
    # --------------------------------------------------------

    @staticmethod
    def calculate_interest(account_number, rate, years):

        rate = Decimal(str(rate))
        years = Decimal(str(years))

        if rate < 0 or years <= 0:
            raise ValueError("Invalid rate or time period!")

        db = Database()

        try:

            db.connect()
            db.connection.start_transaction()

            db.cursor.execute("""
                SELECT balance FROM accounts
                WHERE account_number=%s
                FOR UPDATE
            """, (account_number,))

            account = db.cursor.fetchone()

            if not account:
                raise AccountNotFoundError("Account Not Found!")

            principal = account["balance"]

            interest = (
                principal * rate * years / Decimal("100")
            ).quantize(Decimal("0.01"))

            new_balance = principal + interest

            db.cursor.execute("""
                UPDATE accounts
                SET balance=%s
                WHERE account_number=%s
            """, (new_balance, account_number))

            db.cursor.execute("""
                INSERT INTO transactions
                (account_number, transaction_type, amount, balance_after)
                VALUES(%s, %s, %s, %s)
            """, (
                account_number,
                "INTEREST CREDIT",
                interest,
                new_balance
            ))

            db.connection.commit()

            print("\nSIMPLE INTEREST CREDITED!")
            print("Principal Amount:", principal)
            print("Interest Rate:", rate, "%")
            print("Time Period:", years, "Years")
            print("Interest Earned:", interest)
            print("Updated Balance:", new_balance)

        except (Error, AccountNotFoundError) as e:

            if db.connection:
                db.connection.rollback()

            print("Interest Calculation Error:", e)

        finally:
            db.close()

    # --------------------------------------------------------
    # TRANSACTION HISTORY
    # --------------------------------------------------------

    @staticmethod
    def transaction_history(account_number):

        db = Database()

        try:

            db.connect()

            db.cursor.execute("""
                SELECT transaction_id,
                       transaction_type,
                       amount,
                       transaction_date,
                       balance_after
                FROM transactions
                WHERE account_number=%s
                ORDER BY transaction_date, transaction_id
            """, (account_number,))

            transactions = db.cursor.fetchall()

            if not transactions:
                print("No Transactions Found!")
                return

            print("\n========== TRANSACTION HISTORY ==========")

            for transaction in transactions:

                print("\nTransaction ID:",
                      transaction["transaction_id"])

                print("Transaction Type:",
                      transaction["transaction_type"])

                print("Amount:",
                      transaction["amount"])

                print("Transaction Date:",
                      transaction["transaction_date"])

                print("Balance After Transaction:",
                      transaction["balance_after"])

                print("-------------------------------------")

        except Error as e:

            print("Transaction History Error:", e)

        finally:
            db.close()


# ============================================================
# MAIN MENU-DRIVEN APPLICATION
# ============================================================

def main():

    create_database()

    while True:

        print("\n================================")
        print("       BANK MANAGEMENT SYSTEM")
        print("================================")

        print("1. Create Bank Account")
        print("2. Check Account Balance")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Calculate and Credit Simple Interest")
        print("6. View Transaction History")
        print("7. Exit")

        try:

            choice = int(input("\nEnter Your Choice: "))

            if choice == 1:

                name = input("Enter Customer Name: ").strip()

                deposit = Decimal(
                    input("Enter Initial Deposit: ")
                )

                account = BankAccount(name, deposit)
                account.create_account()

            elif choice == 2:

                account_number = int(
                    input("Enter Account Number: ")
                )

                BankAccount.check_balance(account_number)

            elif choice == 3:

                account_number = int(
                    input("Enter Account Number: ")
                )

                amount = Decimal(
                    input("Enter Deposit Amount: ")
                )

                BankAccount.deposit(account_number, amount)

            elif choice == 4:

                account_number = int(
                    input("Enter Account Number: ")
                )

                amount = Decimal(
                    input("Enter Withdrawal Amount: ")
                )

                BankAccount.withdraw(account_number, amount)

            elif choice == 5:

                account_number = int(
                    input("Enter Account Number: ")
                )

                rate = Decimal(
                    input("Enter Annual Interest Rate (%): ")
                )

                years = Decimal(
                    input("Enter Time Period (Years): ")
                )

                BankAccount.calculate_interest(
                    account_number, rate, years
                )

            elif choice == 6:

                account_number = int(
                    input("Enter Account Number: ")
                )

                BankAccount.transaction_history(account_number)

            elif choice == 7:

                print("Thank You for Using Our Banking System!")
                break

            else:

                print("Invalid Choice! Please Select 1 to 7.")

        except (ValueError, InvalidOperation):
            print("Invalid Input! Please Enter Valid Values.")

        except InvalidAmountError as e:
            print("Amount Error:", e)

        except KeyboardInterrupt:
            print("\nApplication Interrupted.")
            break


# ============================================================
# PROGRAM EXECUTION
# ============================================================

if __name__ == "__main__":
    main()
