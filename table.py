import sqlite3
import os

database="Bank.db"



try:
    if os.path.exists(database):
        conn=sqlite3.connect(database)
        cursor=conn.cursor()
        print("Database is Already exists ...")
        
    else:
        conn=sqlite3.connect(database)
        cursor=conn.cursor()
        print("Connection has been established Sucessfully")


except Exception as ex:
    print("Exception Error")
    print(f"{ex}")




 

# Create Account table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Account(
    Account_number INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    pin INTEGER NOT NULL,
    Balance REAL DEFAULT 0,
    Date TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
)
""")

# create Check_history table

# Create Transaction table
cursor.execute("""
CREATE TABLE IF NOT EXISTS TransactionHistory(
    Transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    Account_number INTEGER,
    Type TEXT NOT NULL,
    Amount REAL,
    Date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(Account_number) REFERENCES Account(Account_number)
)
""")


## loan Table

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Loan (
        Loan_id INTEGER PRIMARY KEY AUTOINCREMENT,
        Account_number INT,
        Amount REAL DEFAULT 0,
        Monthly_Pay_Emi_Amount real,
        Total_EMI INTEGER DEFAULT 0,       
        Payment_Method TEXT,
        Duration TEXT,
        Rate TEXT,
        Status TEXT,        
        Date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        Due_Date DATE,
        Next_Date DATE,
        FOREIGN KEY (Account_number)
        REFERENCES Account(Account_number)
    )
""")

conn.commit()




## Deleted Account table
cursor.execute(
    """create table  if not exists Deleted_Account(
    Del_Account_id INTEGER PRIMARY KEY  AUTOINCREMENT,
    Account_number  int,
    Name TEXT,
    Email TEXT,
    Phone TEXT,
    FOREIGN KEY (Account_number)REFERENCES Account(Account_number))"""
)
 

cursor.execute(
    """create table if not exists Emi_Calculator(
    Emi_id INTEGER PRIMARY KEY AUTOINCREMENT,
    Account_number int,
    Amount REAL ,
    Pay_Amount REAL ,
    FOREIGN KEY(Account_number)REFERENCES Account(Account_number)
    )"""
)

cursor.execute(
    """create table if not exists EMI_History(
    Emi_id INTEGER PRIMARY KEY AUTOINCREMENT,
    Account_Number integer,
    Amount REAL,
    Total_Emi int,
    Filled_Emi int,
    Rest_Emi int,
    Status TEXT,
    Date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(Account_number)REFERENCES Account(Account_number)
    )"""
)


cursor.execute(
    """
create table if not exists Loan_Payment(
Pay_Id INTEGER PRIMARY KEY AUTOINCREMENT,
Account_number int,
Amount REAL,
Paid_Amount,
Rest_Amount,
Date TIMESTAMP DEFUALT CURRENT_TIMESTAMP ,
foreign key(Account_number) REFERENCES Account(Account_number)
)"""
)

cursor.execute("""
    CREATE TABLE ImageAccountHolder (
        Img INTEGER PRIMARY KEY AUTOINCREMENT,
        AccountHolder VARCHAR(20),
        Account_number INTEGER,
        FOREIGN KEY (Account_number)
            REFERENCES Account(Account_number)
    )
""")

cursor.execute("""
    ALTER TABLE Loan
    RENAME COLUMN Pay_Amount TO Monthly_Pay_Amount
""")


    
conn.commit()
