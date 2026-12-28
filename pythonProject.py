
# ============================================================
# PROJECT: E-COMMERCE MANAGEMENT SYSTEM
# TECHNOLOGY: PYTHON OOPS + MYSQL PDBC
# ============================================================

import mysql.connector
from mysql.connector import Error
from datetime import date
from decimal import Decimal


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD"
}


# ============================================================
# DATABASE CLASS
# ============================================================

class Database:

    def __init__(self):
        self.connection = None
        self.cursor = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                **DB_CONFIG,
                database="ecommerce_db"
            )
            self.cursor = self.connection.cursor(dictionary=True)
            return True

        except Error as e:
            print("Database Connection Error:", e)
            return False

    def execute(self, query, values=None):
        self.cursor.execute(query, values or ())

    def fetch_all(self, query, values=None):
        self.execute(query, values)
        return self.cursor.fetchall()

    def fetch_one(self, query, values=None):
        self.execute(query, values)
        return self.cursor.fetchone()

    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.connection and self.connection.is_connected():
            self.connection.close()


# ============================================================
# DATABASE AND TABLE CREATION
# ============================================================

def create_database():

    connection = None
    cursor = None

    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()

        cursor.execute("CREATE DATABASE IF NOT EXISTS ecommerce_db")
        cursor.execute("USE ecommerce_db")

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100) NOT NULL UNIQUE,
                phone VARCHAR(15) NOT NULL,
                address VARCHAR(255) NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                product_id INT AUTO_INCREMENT PRIMARY KEY,
                product_name VARCHAR(100) NOT NULL,
                price DECIMAL(10,2) NOT NULL,
                stock INT NOT NULL DEFAULT 0,
                category VARCHAR(100),
                CHECK (price >= 0),
                CHECK (stock >= 0)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS cart_items (
                cart_id INT AUTO_INCREMENT PRIMARY KEY,
                customer_id INT NOT NULL,
                product_id INT NOT NULL,
                quantity INT NOT NULL,
                UNIQUE(customer_id, product_id),
                FOREIGN KEY(customer_id)
                    REFERENCES customers(customer_id),
                FOREIGN KEY(product_id)
                    REFERENCES products(product_id),
                CHECK(quantity > 0)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id INT AUTO_INCREMENT PRIMARY KEY,
                customer_id INT NOT NULL,
                total_amount DECIMAL(10,2) NOT NULL,
                order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                order_status VARCHAR(30) DEFAULT 'PLACED',
                FOREIGN KEY(customer_id)
                    REFERENCES customers(customer_id)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS order_items (
                order_item_id INT AUTO_INCREMENT PRIMARY KEY,
                order_id INT NOT NULL,
                product_id INT NOT NULL,
                quantity INT NOT NULL,
                price DECIMAL(10,2) NOT NULL,
                FOREIGN KEY(order_id)
                    REFERENCES orders(order_id),
                FOREIGN KEY(product_id)
                    REFERENCES products(product_id)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS payments (
                payment_id INT AUTO_INCREMENT PRIMARY KEY,
                order_id INT NOT NULL,
                payment_method VARCHAR(30) NOT NULL,
                amount DECIMAL(10,2) NOT NULL,
                payment_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                payment_status VARCHAR(30) NOT NULL,
                FOREIGN KEY(order_id)
                    REFERENCES orders(order_id)
            )
        """)

        connection.commit()
        print("Database and tables created successfully!")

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
# CUSTOMER CLASS
# ============================================================

class Customer:

    def __init__(self, name, email, phone, address):
        self.__name = name
        self.__email = email
        self.__phone = phone
        self.__address = address

    def register(self):

        db = Database()

        try:
            if not db.connect():
                return

            query = """
                INSERT INTO customers(name, email, phone, address)
                VALUES(%s, %s, %s, %s)
            """

            db.execute(query, (
                self.__name,
                self.__email,
                self.__phone,
                self.__address
            ))

            db.connection.commit()

            print("Customer Registered Successfully!")
            print("Customer ID:", db.cursor.lastrowid)

        except Error as e:
            db.connection.rollback()
            print("Registration Error:", e)

        finally:
            db.close()

    @staticmethod
    def display_customers():

        db = Database()

        try:
            if not db.connect():
                return

            customers = db.fetch_all("SELECT * FROM customers")

            for customer in customers:
                print(customer)

        except Error as e:
            print("Error:", e)

        finally:
            db.close()

    @staticmethod
    def search_customer(customer_id):

        db = Database()

        try:
            if not db.connect():
                return

            customer = db.fetch_one(
                "SELECT * FROM customers WHERE customer_id=%s",
                (customer_id,)
            )

            if customer:
                print(customer)
            else:
                print("Customer Not Found!")

        except Error as e:
            print("Error:", e)

        finally:
            db.close()


# ============================================================
# PRODUCT CLASS
# ============================================================

class Product:

    def __init__(self, product_name, price, stock, category):
        self.product_name = product_name
        self.price = Decimal(str(price))
        self.stock = stock
        self.category = category

    def add_product(self):

        if self.price < 0 or self.stock < 0:
            print("Invalid price or stock!")
            return

        db = Database()

        try:
            if not db.connect():
                return

            query = """
                INSERT INTO products(product_name, price, stock, category)
                VALUES(%s, %s, %s, %s)
            """

            db.execute(query, (
                self.product_name,
                self.price,
                self.stock,
                self.category
            ))

            db.connection.commit()
            print("Product Added Successfully!")

        except Error as e:
            db.connection.rollback()
            print("Product Error:", e)

        finally:
            db.close()

    @staticmethod
    def display_products():

        db = Database()

        try:
            if not db.connect():
                return

            products = db.fetch_all("SELECT * FROM products")

            for product in products:
                print(product)

        except Error as e:
            print("Error:", e)

        finally:
            db.close()

    @staticmethod
    def search_product(keyword):

        db = Database()

        try:
            if not db.connect():
                return

            query = """
                SELECT * FROM products
                WHERE product_id=%s OR product_name LIKE %s
            """

            try:
                product_id = int(keyword)
            except ValueError:
                product_id = -1

            products = db.fetch_all(
                query,
                (product_id, "%" + keyword + "%")
            )

            for product in products:
                print(product)

            if not products:
                print("Product Not Found!")

        except Error as e:
            print("Error:", e)

        finally:
            db.close()

    @staticmethod
    def update_product(product_id, price, stock):

        if price < 0 or stock < 0:
            print("Invalid price or stock!")
            return

        db = Database()

        try:
            if not db.connect():
                return

            db.execute("""
                UPDATE products
                SET price=%s, stock=%s
                WHERE product_id=%s
            """, (price, stock, product_id))

            if db.cursor.rowcount == 0:
                print("Product Not Found!")
            else:
                db.connection.commit()
                print("Product Updated Successfully!")

        except Error as e:
            db.connection.rollback()
            print("Error:", e)

        finally:
            db.close()

    @staticmethod
    def out_of_stock():

        db = Database()

        try:
            if not db.connect():
                return

            products = db.fetch_all(
                "SELECT * FROM products WHERE stock=0"
            )

            for product in products:
                print(product)

        except Error as e:
            print("Error:", e)

        finally:
            db.close()


# ============================================================
# INHERITANCE AND POLYMORPHISM
# ============================================================

class BaseManager:

    def __init__(self, customer_id):
        self.customer_id = customer_id

    def show_details(self):
        raise NotImplementedError


class Cart(BaseManager):

    def show_details(self):
        print("Shopping Cart for Customer:", self.customer_id)

    def add_to_cart(self, product_id, quantity):

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            return

        db = Database()

        try:
            if not db.connect():
                return

            product = db.fetch_one(
                "SELECT * FROM products WHERE product_id=%s",
                (product_id,)
            )

            if not product:
                print("Product Not Found!")
                return

            existing = db.fetch_one("""
                SELECT * FROM cart_items
                WHERE customer_id=%s AND product_id=%s
            """, (self.customer_id, product_id))

            new_quantity = quantity

            if existing:
                new_quantity += existing["quantity"]

            if new_quantity > product["stock"]:
                print("Insufficient Stock!")
                return

            if existing:
                db.execute("""
                    UPDATE cart_items
                    SET quantity=%s
                    WHERE customer_id=%s AND product_id=%s
                """, (new_quantity, self.customer_id, product_id))

            else:
                db.execute("""
                    INSERT INTO cart_items(customer_id, product_id, quantity)
                    VALUES(%s, %s, %s)
                """, (self.customer_id, product_id, quantity))

            db.connection.commit()
            print("Product Added to Cart!")

        except Error as e:
            db.connection.rollback()
            print("Cart Error:", e)

        finally:
            db.close()

    def update_cart(self, product_id, quantity):

        if quantity <= 0:
            print("Invalid Quantity!")
            return

        db = Database()

        try:
            if not db.connect():
                return

            product = db.fetch_one(
                "SELECT stock FROM products WHERE product_id=%s",
                (product_id,)
            )

            if not product:
                print("Product Not Found!")
                return

            if quantity > product["stock"]:
                print("Insufficient Stock!")
                return

            db.execute("""
                UPDATE cart_items
                SET quantity=%s
                WHERE customer_id=%s AND product_id=%s
            """, (quantity, self.customer_id, product_id))

            if db.cursor.rowcount == 0:
                print("Cart Item Not Found!")
            else:
                db.connection.commit()
                print("Cart Updated Successfully!")

        except Error as e:
            db.connection.rollback()
            print("Error:", e)

        finally:
            db.close()

    def remove_from_cart(self, product_id):

        db = Database()

        try:
            if not db.connect():
                return

            db.execute("""
                DELETE FROM cart_items
                WHERE customer_id=%s AND product_id=%s
            """, (self.customer_id, product_id))

            if db.cursor.rowcount == 0:
                print("Cart Item Not Found!")
            else:
                db.connection.commit()
                print("Product Removed from Cart!")

        except Error as e:
            db.connection.rollback()
            print("Error:", e)

        finally:
            db.close()

    def view_cart(self):

        db = Database()

        try:
            if not db.connect():
                return

            items = db.fetch_all("""
                SELECT p.product_id, p.product_name,
                       p.price, c.quantity,
                       (p.price * c.quantity) AS subtotal
                FROM cart_items c
                JOIN products p ON c.product_id=p.product_id
                WHERE c.customer_id=%s
            """, (self.customer_id,))

            total = Decimal("0.00")

            for item in items:
                print(item)
                total += item["subtotal"]

            print("Total Cart Amount:", total)

        except Error as e:
            print("Error:", e)

        finally:
            db.close()

    def calculate_total(self):

        db = Database()

        try:
            if not db.connect():
                return Decimal("0.00")

            result = db.fetch_one("""
                SELECT COALESCE(SUM(p.price * c.quantity), 0) AS total
                FROM cart_items c
                JOIN products p ON c.product_id=p.product_id
                WHERE c.customer_id=%s
            """, (self.customer_id,))

            return Decimal(str(result["total"]))

        except Error as e:
            print("Error:", e)
            return Decimal("0.00")

        finally:
            db.close()


# ============================================================
# PAYMENT CLASS
# ============================================================

class Payment(BaseManager):

    def show_details(self):
        print("Payment Management")

    def make_payment(self, order_id, amount, method):

        allowed_methods = ["UPI", "CARD", "COD"]

        if method not in allowed_methods:
            print("Invalid Payment Method!")
            return False

        db = Database()

        try:
            if not db.connect():
                return False

            order = db.fetch_one("""
                SELECT order_id, total_amount, order_status
                FROM orders
                WHERE order_id=%s AND customer_id=%s
                FOR UPDATE
            """, (order_id, self.customer_id))

            if not order or order["order_status"] != "PLACED":
                print("Invalid or already processed order!")
                return False

            if Decimal(str(order["total_amount"])) != Decimal(str(amount)):
                print("Payment amount mismatch!")
                return False

            # Simulated payment only.
            # No real card or UPI details are collected.
            status = "PENDING" if method == "COD" else "SUCCESS"

            db.execute("""
                INSERT INTO payments
                (order_id, payment_method, amount, payment_status)
                VALUES(%s, %s, %s, %s)
            """, (order_id, method, amount, status))

            db.connection.commit()

            print("Payment Recorded Successfully!")
            print("Payment Status:", status)

            return True

        except Error as e:
            db.connection.rollback()
            print("Payment Error:", e)
            return False

        finally:
            db.close()


# ============================================================
# ORDER CLASS
# ============================================================

class Order(BaseManager):

    def show_details(self):
        print("Order Management for Customer:", self.customer_id)

    def place_order(self, payment_method):

        if payment_method not in ["UPI", "CARD", "COD"]:
            print("Invalid Payment Method!")
            return

        db = Database()

        try:
            if not db.connect():
                return

            db.connection.start_transaction()

            customer = db.fetch_one("""
                SELECT customer_id FROM customers
                WHERE customer_id=%s
            """, (self.customer_id,))

            if not customer:
                raise ValueError("Customer does not exist!")

            cart_items = db.fetch_all("""
                SELECT p.product_id, p.product_name,
                       p.price, p.stock, c.quantity
                FROM cart_items c
                JOIN products p ON c.product_id=p.product_id
                WHERE c.customer_id=%s
                FOR UPDATE
            """, (self.customer_id,))

            if not cart_items:
                raise ValueError("Shopping Cart is Empty!")

            total = Decimal("0.00")

            for item in cart_items:

                if item["quantity"] <= 0:
                    raise ValueError("Invalid quantity!")

                if item["quantity"] > item["stock"]:
                    raise ValueError(
                        "Insufficient stock for " + item["product_name"]
                    )

                total += item["price"] * item["quantity"]

            # Create order
            db.execute("""
                INSERT INTO orders(customer_id, total_amount, order_status)
                VALUES(%s, %s, 'PLACED')
            """, (self.customer_id, total))

            order_id = db.cursor.lastrowid

            # Store order items and reduce stock
            for item in cart_items:

                db.execute("""
                    INSERT INTO order_items
                    (order_id, product_id, quantity, price)
                    VALUES(%s, %s, %s, %s)
                """, (
                    order_id,
                    item["product_id"],
                    item["quantity"],
                    item["price"]
                ))

                db.execute("""
                    UPDATE products
                    SET stock=stock-%s
                    WHERE product_id=%s AND stock >= %s
                """, (
                    item["quantity"],
                    item["product_id"],
                    item["quantity"]
                ))

                if db.cursor.rowcount != 1:
                    raise ValueError("Stock update failed!")

            status = "PENDING" if payment_method == "COD" else "SUCCESS"

            # Simulated payment record
            db.execute("""
                INSERT INTO payments
                (order_id, payment_method, amount, payment_status)
                VALUES(%s, %s, %s, %s)
            """, (order_id, payment_method, total, status))

            # Empty cart after successful checkout
            db.execute("""
                DELETE FROM cart_items
                WHERE customer_id=%s
            """, (self.customer_id,))

            # Commit all changes together
            db.connection.commit()

            print("\nORDER PLACED SUCCESSFULLY!")
            print("Order ID:", order_id)
            print("Total Amount:", total)
            print("Payment Method:", payment_method)
            print("Payment Status:", status)

        except (Error, ValueError) as e:

            db.connection.rollback()
            print("Checkout Failed:", e)
            print("All checkout changes rolled back.")

        finally:
            db.close()

    def order_history(self):

        db = Database()

        try:
            if not db.connect():
                return

            orders = db.fetch_all("""
                SELECT * FROM orders
                WHERE customer_id=%s
                ORDER BY order_date DESC
            """, (self.customer_id,))

            if not orders:
                print("No Previous Orders!")
                return

            for order in orders:

                print("\nOrder:", order)

                items = db.fetch_all("""
                    SELECT p.product_name,
                           oi.quantity, oi.price,
                           oi.quantity * oi.price AS subtotal
                    FROM order_items oi
                    JOIN products p ON oi.product_id=p.product_id
                    WHERE oi.order_id=%s
                """, (order["order_id"],))

                for item in items:
                    print("Item:", item)

                payments = db.fetch_all("""
                    SELECT * FROM payments
                    WHERE order_id=%s
                """, (order["order_id"],))

                for payment in payments:
                    print("Payment:", payment)

        except Error as e:
            print("Order History Error:", e)

        finally:
            db.close()

    def cancel_order(self, order_id):

        db = Database()

        try:
            if not db.connect():
                return

            db.connection.start_transaction()

            order = db.fetch_one("""
                SELECT * FROM orders
                WHERE order_id=%s AND customer_id=%s
                FOR UPDATE
            """, (order_id, self.customer_id))

            if not order or order["order_status"] != "PLACED":
                raise ValueError("Order cannot be cancelled!")

            items = db.fetch_all("""
                SELECT product_id, quantity
                FROM order_items
                WHERE order_id=%s
            """, (order_id,))

            # Restore stock
            for item in items:
                db.execute("""
                    UPDATE products
                    SET stock=stock+%s
                    WHERE product_id=%s
                """, (item["quantity"], item["product_id"]))

            db.execute("""
                UPDATE orders
                SET order_status='CANCELLED'
                WHERE order_id=%s
            """, (order_id,))

            db.execute("""
                UPDATE payments
                SET payment_status='REFUND_REQUIRED'
                WHERE order_id=%s AND payment_status='SUCCESS'
            """, (order_id,))

            db.connection.commit()

            print("Order Cancelled Successfully!")
            print("Stock Restored Successfully!")

        except (Error, ValueError) as e:
            db.connection.rollback()
            print("Cancellation Error:", e)

        finally:
            db.close()


# ============================================================
# SALES REPORT
# ============================================================

class SalesReport:

    @staticmethod
    def total_sales():

        db = Database()

        try:
            if not db.connect():
                return

            result = db.fetch_one("""
                SELECT COALESCE(SUM(total_amount), 0) AS total_sales
                FROM orders
                WHERE order_status='PLACED'
            """)

            print("Total Sales:", result["total_sales"])

        except Error as e:
            print("Error:", e)

        finally:
            db.close()

    @staticmethod
    def best_selling_products():

        db = Database()

        try:
            if not db.connect():
                return

            products = db.fetch_all("""
                SELECT p.product_name,
                       SUM(oi.quantity) AS total_sold
                FROM order_items oi
                JOIN products p ON oi.product_id=p.product_id
                JOIN orders o ON oi.order_id=o.order_id
                WHERE o.order_status='PLACED'
                GROUP BY p.product_id, p.product_name
                ORDER BY total_sold DESC
            """)

            print("\nBEST SELLING PRODUCTS")

            for product in products:
                print(product)

        except Error as e:
            print("Error:", e)

        finally:
            db.close()


# ============================================================
# MAIN APPLICATION
# ============================================================

def main():

    create_database()

    while True:

        print("\n================================")
        print(" E-COMMERCE MANAGEMENT SYSTEM")
        print("================================")

        print("1. Register Customer")
        print("2. Display Customers")
        print("3. Search Customer")
        print("4. Add Product")
        print("5. Display Products")
        print("6. Search Product")
        print("7. Update Product")
        print("8. Display Out of Stock Products")
        print("9. Add Product to Cart")
        print("10. Update Cart")
        print("11. Remove Cart Item")
        print("12. View Cart")
        print("13. Calculate Cart Total")
        print("14. Place Order")
        print("15. View Order History")
        print("16. Cancel Order")
        print("17. Total Sales Report")
        print("18. Best Selling Products")
        print("19. Exit")

        try:
            choice = int(input("\nEnter Your Choice: "))

            if choice == 1:

                name = input("Enter Name: ").strip()
                email = input("Enter Email: ").strip()
                phone = input("Enter Phone: ").strip()
                address = input("Enter Address: ").strip()

                if not all([name, email, phone, address]):
                    print("All fields are required!")
                    continue

                Customer(name, email, phone, address).register()

            elif choice == 2:
                Customer.display_customers()

            elif choice == 3:
                customer_id = int(input("Enter Customer ID: "))
                Customer.search_customer(customer_id)

            elif choice == 4:

                name = input("Enter Product Name: ").strip()
                price = Decimal(input("Enter Price: "))
                stock = int(input("Enter Stock: "))
                category = input("Enter Category: ").strip()

                if not name or not category:
                    print("Name and category are required!")
                    continue

                Product(name, price, stock, category).add_product()

            elif choice == 5:
                Product.display_products()

            elif choice == 6:
                keyword = input("Enter Product ID or Name: ")
                Product.search_product(keyword)

            elif choice == 7:

                product_id = int(input("Enter Product ID: "))
                price = Decimal(input("Enter New Price: "))
                stock = int(input("Enter New Stock: "))

                Product.update_product(product_id, price, stock)

            elif choice == 8:
                Product.out_of_stock()

            elif choice == 9:

                customer_id = int(input("Enter Customer ID: "))
                product_id = int(input("Enter Product ID: "))
                quantity = int(input("Enter Quantity: "))

                cart = Cart(customer_id)
                cart.add_to_cart(product_id, quantity)

            elif choice == 10:

                customer_id = int(input("Enter Customer ID: "))
                product_id = int(input("Enter Product ID: "))
                quantity = int(input("Enter New Quantity: "))

                cart = Cart(customer_id)
                cart.update_cart(product_id, quantity)

            elif choice == 11:

                customer_id = int(input("Enter Customer ID: "))
                product_id = int(input("Enter Product ID: "))

                Cart(customer_id).remove_from_cart(product_id)

            elif choice == 12:

                customer_id = int(input("Enter Customer ID: "))
                cart = Cart(customer_id)
                cart.show_details()
                cart.view_cart()

            elif choice == 13:

                customer_id = int(input("Enter Customer ID: "))
                cart = Cart(customer_id)

                print("Cart Total:", cart.calculate_total())

            elif choice == 14:

                customer_id = int(input("Enter Customer ID: "))

                print("1. UPI")
                print("2. CARD")
                print("3. COD")

                payment_choice = input("Select Payment Method: ")

                methods = {
                    "1": "UPI",
                    "2": "CARD",
                    "3": "COD"
                }

                method = methods.get(payment_choice)

                if not method:
                    print("Invalid Payment Method!")
                    continue

                Order(customer_id).place_order(method)

            elif choice == 15:

                customer_id = int(input("Enter Customer ID: "))
                Order(customer_id).order_history()

            elif choice == 16:

                customer_id = int(input("Enter Customer ID: "))
                order_id = int(input("Enter Order ID: "))

                Order(customer_id).cancel_order(order_id)

            elif choice == 17:
                SalesReport.total_sales()

            elif choice == 18:
                SalesReport.best_selling_products()

            elif choice == 19:
                print("Thank You for Using E-Commerce System!")
                break

            else:
                print("Invalid Choice! Please Try Again.")

        except (ValueError, TypeError) as e:
            print("Invalid Input:", e)

        except KeyboardInterrupt:
            print("\nApplication Interrupted.")
            break


# ============================================================
# PROGRAM EXECUTION
# ============================================================

if __name__ == "__main__":
    main()
