import mysql.connector
from getpass import getpass
from mysql.connector import Error

try:
    pwd = getpass("Enter the Password:")
    conn = mysql.connector.Connect(
        host = "localhost",
        user = "root",
        port = "3306",
        password = pwd
    )
    if conn.is_connected():
        print("My Sql is Connected...")

except Error as e:
    print("Connection Failed",e)
    exit()


cursor = conn.cursor()
cursor.execute("create database if not exists purchase")
print("Database Created....")

cursor.execute("use purchase")

class add_pro:
    def table_cart(self):
        cursor.execute("""Create table if not exists items 
                       (id INT PRIMARY KEY AUTO_INCREMENT, 
                       product VARCHAR(20), qty INT NOT NULL, 
                       price FLOAT NOT NULL)""")
        print("Product Table Created......")

    def add_cart(self):
        pro_name=input("Enter Product Name:")
        pro_qty=int(input("Enter Product Quantity:"))
        pro_price=float(input("Enter the Price for you Mentioned Product:"))
        cursor.execute("""Insert into items (product, qty, price)
                        VALUES(%s,%s,%s)""",
                        (pro_name, pro_qty, pro_price))
        print("Details Added to Items......")
        conn.commit()
    
    def purchase_cart(self):
        buy_item=input("Enter Your Needed Product:")
        buy_qty = int(input("Enter Quantity to Purchase: "))
        cursor.execute("SELECT id, product, qty, " \
                    "price FROM items WHERE product = %s",(buy_item,))

        check = cursor.fetchone()
        if check:
            pid = check[0]
            name = check[1]
            stock = check[2]
            price= check[3]

            if stock >= buy_qty:
                total_price = price * buy_qty
                remaining_stock = stock - buy_qty
                cursor.execute("UPDATE items SET " \
                "qty = %s WHERE id = %s",(remaining_stock, pid))
                conn.commit()

                print("\nPurchase Successful")
                print("Product :", name)
                print("Price per Item :", price)
                print("Purchased Qty :", buy_qty)
                print("Total Price :", total_price)
                print("Remaining Stock :", remaining_stock)

            else:
                print("Insufficient Stock!")

        else:
            print("Product Not Found")


    def view_cart(self):
        cursor.execute("select * from items")
        display=cursor.fetchall()

        if display:
            for d in display:
                print(d)
        else:
            print("Cart is Empty")
    

class shopping:
        def record(self):
            cursor.execute("""create table if not exists 
                           cust (id INT PRIMARY KEY AUTO_INCREMENT, 
                            cust_name VARCHAR(25), 
                            email VARCHAR(50) UNIQUE, 
                            password VARCHAR(50) NOT NULL)""")
            print("User Table Created>>>>>")

        def register(self):
            name = input("Enter the customer Name:")
            mail = input("Enter your Email ID:")
            password = input("Enter your Password:")
            cursor.execute("""insert into cust 
                        (cust_name, email, password) 
                        values(%s,%s,%s)""", (name,mail,password))
            conn.commit()
            print("Customer Added//////////")
            conn.commit()

        def log(self):
            email = input("Enter your Register Email:")
            password = input("Enter Your Registered Password:")
            cursor.execute("SELECT * FROM cust WHERE email = %s",
                           (email,))
            check=cursor.fetchone()

            if check:
                if check[3]==password:
                    print("Login Successful....")
                    call=add_pro()
                    call.view_cart()
                    call.purchase_cart()
                    
                else:
                    print("Incorrect Password.")

while True:
    c=shopping()
    d=add_pro()
    print("1.Add Product")
    print("2.Register")
    print("3.Login")
    print("4.Exit")
    choice=input("Enter Choice : ")
    
    if choice == "1":
        d.table_cart()
        d.add_cart()
    elif choice == "2":
        c.record()
        c.register()
    elif choice == "3":
        c.log()
    elif choice == "4":
        print("Thank You")
        break
    else:
        print("Invalid Choice..")
cursor.close()
conn.close()

    