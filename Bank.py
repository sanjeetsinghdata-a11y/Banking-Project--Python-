import sqlite3
import os
import random as rnd
import pywhatkit as py
from datetime import datetime, timedelta
from datetime import date 
from dateutil.relativedelta import relativedelta
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
import smtplib
import ssl
from email.message import EmailMessage,Message
import cv2
scheduler = BackgroundScheduler()

#from twilio.rest import Client





database = "bank.db" 

# Connect to the database

if os.path.exists(database):
    conn = sqlite3.connect(database)
    cursor = conn.cursor()
    print("Connection has been established sucesfully ")
else:
    print("Failed to Establish Connection between the server and Database")
    exit


#email connection establishmentation
 
 

  


class Bank:
    def __init__(self,conn):
        self.conn=conn         
        self.cursor=conn.cursor()
        self.scheduler = BackgroundScheduler()
        self.sender="siddharthroy3253@gmail.com"
        self.password="ytvx nuzz slpk rmpx"
        
        

        #self.client=Client(self.Bank_sid,self.Bank_Auth)



# OPEN ACCOUNT FUNCTION  

    
    


    
    def Seng_msg(self, msg_, Email, Subject):
        try:

            msg = EmailMessage()
            msg["Subject"] = Subject
            msg["From"] = self.sender
            msg["To"] = Email
            msg.set_content(str(msg_))

            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls()
                server.login(self.sender, self.password)
                server.send_message(msg)

            return True

        except Exception as err:
            print(f"Email Error: {err}")
            return False
        

    
    def Open_Account(self, Name, Pin, Amount, Phone, Email):

        Account_number = rnd.randint(1111, 9999)

        try:
            self.cursor.execute(
                """
                INSERT INTO Account
                (Account_number, Name, Pin, Balance, Phone, Email)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (Account_number, Name, Pin, Amount, Phone, Email)
            )

            self.cursor.execute(
                """
                INSERT INTO TransactionHistory
                (Account_number, Type, Amount)
                VALUES (?, ?, ?)
                """,
                (Account_number, "Opening Amount", Amount)
            )

            self.conn.commit()

            print("Account successfully created.")
            print("Account number:", Account_number)

            msg = f"""
            Dear {Name},

            Your bank account has been opened successfully.

            Account Number: {Account_number}
            Opening Balance: ₹{Amount}

            Thank you for banking with us.
            """

            sent = self.Seng_msg(
                msg, Email, "Opening Account Message"
            )

            if not sent:
                print("Account created, but confirmation email failed.")

            return Account_number

        except sqlite3.Error as e:
            self.conn.rollback()
            print("Account creation failed:", e)
            return None

    
# DEPOSIT AMOUNT FUNCTION


    def Deposit(self,Account_number,Amount,Pin):
        
        try:
            self.cursor.execute('select Name,Balance,pin,Phone,Date,Email from Account where Account_number=?',(Account_number,))
            row=self.cursor.fetchone()

            if  row is None:
                print("Account does not exists ")
                return
            
            
            Name,Balance,pin,Phone,Date,Email=row

            


            if Pin!=pin:
                print("Invalid Pin Number")
                return

            if Amount>0:
                Balance+=Amount
                self.cursor.execute('update Account Set Balance=? where Account_number=?',(Balance,Account_number,))
                self.cursor.execute('insert into TransactionHistory (Account_number,Type,Amount) values(?,?,?)',(Account_number,"Deposit",Amount))
                self.conn.commit()
                print(f'Balance is :{Balance}')
            else:
                print('Insufficient Amount')
            

            
        
       
            msg=f"""
                    ==============================
                            DEPOSIT RECEIPT
                    ==============================
                    Transaction Status : SUCCESS
                    Account Number     : {Account_number}
                    Account Holder     : {Name}
                    Amount Deposited   : ₹{Amount}
                    Available Balance  : ₹{Balance}
                    ==============================
                    Thank you for banking with us.
                    ==============================
                    """

            sent=self.Seng_msg(msg,Email,"Deposit Amount")

        
            if sent:
                print(f"Message sent to linked  {Email}")
                
            else:
                print("Msg Has been sent on Linked Phone number ")
        except sqlite3.Error as err:
            cursor.conn.rollback()
            print(f"{err}")


# WITHDRAW AMOUNT FUNCTION 


         
    def Withdraw(self,Account_number,Amount,Pin):
        try:

            self.cursor.execute('select Name, Balance ,Phone,pin ,Date,Email from Account where Account_number=?',(Account_number,))
            row=self.cursor.fetchone()
            if  not row:
                print("Account does not existss")
                return 
            
            Name,Balance,Phone,pin,Date,Email=row
            
            if Pin!=pin:
                print("Invalid Pin Number")
                return
            else:

                if Balance>=Amount: 
                    Balance-=Amount
                    self.cursor.execute('update Account set Balance=?  where Account_number=?',(Balance,Account_number))
                    self.cursor.execute('insert into TransactionHistory (Account_number,Type,Amount) values(?,?,?)',(Account_number,"Withdraw",Amount))
                    self.conn.commit()
                    print(F"Amount {Amount} Created from Account number {Account_number}")
                    print(F"Balance is :{Balance}")
                else:
                    print("Insufficient Balance")

                

                
        
        
            message=f"""
                ==============================
                        Withdraw RECEIPT
                ==============================
                Transaction Status : SUCCESS
                Account Number     : {Account_number}
                Account Holder     : {Name}
                Amount Withdraw   : ₹{Amount}
                Available Balance  : ₹{Balance}
                ==============================
                Thank you for banking with us.
                ==============================
                """

            sent=self.Seng_msg(message,Email,"Withdraw Amount")

         
            if sent:
                print(f"message has been  sent to the linked  Email {Email}")
                
            else:
                print("Msg Has been sent on Linked Phone number ")
        except sqlite3.Error as err:
            cursor.conn.rollback()
            print("failed to sent message")
    
        
            




# CHECK BALANCE FUNCTION

            
            
    def Check_Balance(self,Account_number,Pin):
        try:
            self.cursor.execute('Select Balance,Name,pin,Phone,Email from Account where Account_number=?',(Account_number,))
            row=self.cursor.fetchone()
            if not row:
                print("Account does not exists")
                return
            Balance,Name,pin,Phone,Email=row

            if Pin!=pin:
                print("Invalid Pin number")
                return 
            else:
                print(F"Balance is :{Balance}")
            
            
            
            message=f"""
                ==============================
                        Check Balance RECEIPT
                ==============================
                Transaction Status : SUCCESS
                Account Number     : {Account_number}
                Account Holder     : {Name}                 
                Available Balance  : ₹{Balance}
                ==============================
                Thank you for banking with us.
                ==============================
                """
        

            sent=self.Seng_msg(message,Email,"Balance Amount")
        
            if  sent:
                print(f"message has been sent to the Linked {Email}")
                return
            else:
                print("Msg Has been sent on Linked Phone number ")
        except sqlite3.Error as err:
            cursor.conn.rollback()
            print(f"{err}")
            



 # GET ALL THE TRANSECTION HISTORY FUNCTION
 #
 #    

            
    def Check_History(self, Account_number, Pin):
            print("======= CHECK TRANSACTION HISTORY =======")

            # Fetch only the required account columns
            self.cursor.execute(
                """
                SELECT Name, Balance, pin, Phone, Email
                FROM Account
                WHERE Account_number = ?
                """,
                (Account_number,)
            )

            row = self.cursor.fetchone()

            if row is None:
                print("Account does not exist.")
                return

            Name, Balance, db_pin, Phone, Email = row

            if str(Pin) != str(db_pin):
                print("Invalid PIN Number.")
                return

            # Fetch all transactions
            self.cursor.execute(
                """
                SELECT Type, Amount, Date
                FROM TransactionHistory
                WHERE Account_number = ?
                ORDER BY Date ASC
                """,
                (Account_number,)
            )

            transactions = self.cursor.fetchall()

            if not transactions:
                print("No transaction history found.")
                return

            print("\n========== TRANSACTION HISTORY ==========")

            message = f"""
                TRANSACTION HISTORY
                ----------------------------
                Account Holder : {Name}
                Account Number : {Account_number}
                Available Balance : ₹{Balance}

        """

            for Type, Amount, Date in transactions:
                print(f"{Type} | ₹{Amount} | {Date}")

                message += f"""
                Transaction Type : {Type}
                Amount           : ₹{Amount}
                Date & Time      : {Date}
                ----------------------------
                """

            message += f"""
                Available Balance : ₹{Balance}
                Status : SUCCESS
                """

            # Send transaction history to registered email
            if Email:
                sent = self.Seng_msg(
                    message,
                    Email,
                    "Transaction History"
                )

                if sent:
                    print("Transaction history email sent successfully.")
                else:
                    print("Transaction history displayed, but email could not be sent.")

            else:
                print("No registered email address found.")



    def Check_Details(self,Account_number,Pin):
        try:
            self.cursor.execute('select Name,Balance, Account_number ,pin ,Date,Email from Account where Account_number=?',(Account_number,))
            row=self.cursor.fetchone()
            if not row:
                print("Account does not exists ")
                return
            if Pin!=row[3]:
                print("Invalid Pin Number")
                return
            
            print(f"Name :{row[0]}")
            print(f"Balance :{row[1]}")
            print(f"Account Number :{row[2]}")
            print(f"Pin Number :{row[3]}")
        
        except sqlite3.Error as e:
            cursor.connection.rollback()
            print(f"{e}")




## PASSWORD CHANGE FUNCTIION

    
    def password_changed(self,Account_number,phone):
        try:
        
            self.cursor.execute('select Phone,Email,Date from Account  where Account_number=?',(Account_number,))
            row=self.cursor.fetchone()
            

            db_phone, Email, Date = row
            phone = str(phone).strip()
            db_phone = str(db_phone).strip()

            if len(phone) == 10 and phone == db_phone:
                print("Phone number is verified.")
            else:
                print("Invalid phone number.")
                return False
                            
            
            
            
            otp = rnd.randint(1000, 9999)

            subject = "Password Change OTP"

            message = f"""
            Your OTP is {otp}.

            Do not share this OTP with anyone.

            Date: {Date}
            """
            
            
            
         
            sent = self.Seng_msg(
            message,
            Email,
            "OTP Verification"
            )

            if sent:
                print(f"Message successfully sent to {Email}")
            
            else:
                print("Failed to send OTP.")
                return False


            # OTP verification
            attempts = 3

            while attempts > 0:

                user_otp = input("Enter OTP: ").strip()

                if user_otp == str(otp):
                    print("OTP verified successfully.")
                    break

                attempts -= 1

                if attempts > 0:
                    print(f"Invalid OTP. Attempts remaining: {attempts}")
                else:
                    print("Maximum attempts reached.")
                    return False
        

            try:
                new_pass=int(input('Enter the New PAssword '))
                confirm_pass=int(input("Enter  the  confirm password"))
                if new_pass!=confirm_pass:
                    print("Password Does not Match ")
                    return
                
                self.cursor.execute('Update Account set pin=? where Account_number=?',(new_pass,Account_number,))
                self.conn.commit()
                print('Password has been changed ')
                print(f"your new Account Pin is :{new_pass}")

            except sqlite3.Error as err:
                print(f"{err}")
                print('Enter Valid number')
        except Exception as e:
             print(f"{e}")
 

        

# TRANSFER AMOUNT TO THE ANOTHER ACCOUNT 



    def Transfer_Amount(self,Account_number,Pin):
        try:
            self.cursor.execute('select Balance ,pin ,Phone,Date,Email from Account where Account_number=?',(Account_number,))
            sender=self.cursor.fetchone()


            if sender is None:
                print('your Account number is Invalid Enter Valid ')
                return
            
            sender_balance,pin,Phone,Date,Email=sender
            
            if Pin!=pin:
                print('Invalid Pin Number')
                return


            
            Receiver_Account=int(input("Enter Receiver Account number"))
            Amount=float(input("Enter Amount you to Transfer "))

            if Amount<=0:
                print("Invalid Amount")
                return 
            
            self.cursor.execute('select Name,Balance, Phone from Account where Account_number=?',(Receiver_Account,))
            receiver=self.cursor.fetchone()
            Name,Balance,Phone=receiver

            if receiver is None:
                print('Receiver Account Not Found')
                return
            
            Receiver_Balance=receiver[0]

            if sender_balance>=Amount:
                Sender_remaning_balance=sender_balance-Amount
                Receiver_Balance+=Amount

                self.cursor.execute('Update Account set Balance=? where Account_number=?',(Sender_remaning_balance,Account_number))

                self.cursor.execute('Update Account set Balance=? where Account_number=?',(Receiver_Balance,Receiver_Account) )

                self.cursor.execute('insert into TransactionHistory (Account_number,Type,Amount,Refference_Account) values(?,?,?,?)',(Account_number,"Sent Money",Amount,Receiver_Account))

                self.cursor.execute('insert into TransactionHistory (Account_number,Type,Amount,Refference_Account) values(?,?,?,?)',(Receiver_Account,"Receive Money",Amount,Account_number))

                self.conn.commit()

                print(f"Money Transfer {Amount} Into Account number :{Receiver_Account}")
                print(f"Sender Balance is :{Sender_remaning_balance}")
                print(f'Receiver Balance is :{Receiver_Balance} ')
                
                message=f"""
                Dear {Name},

                Your fund transfer has been completed successfully.

                Transaction Details:
                - Transaction Type: Money Transfer
                - From Account: {sender}
                - To Account: {Receiver_Account}
                - Amount: {Amount}
                - Transaction Status: Successful
                - Transaction Date: {Date}

                The amount has been debited from your account.

                Thank you for banking with us.

                Regards,  
                Customer Banking Services
                """

                try:
                    sent=self.Seng_msg(message,Email,"Fund Transfer Successful – Transaction Confirmation")
                    if sent:
                        print(f"Amount have been sent to the {Receiver_Account}")
                    else:
                        print(f"failed to sent message")
                except Exception as e:
                    print(f"{e}")
                    
                 
            else:
                msg=f"""
                Dear Customer,

                    Your fund transfer could not be completed due to insufficient account balance.

                    Transaction Details:
                    - Transaction Type: Money Transfer
                    - Beneficiary Account: {sender_balance}
                    - Transfer Amount: {Amount}
                    - Transaction Status: Failed
                    - Reason: Insufficient {Balance}

                    No amount has been debited from your account.

                    Please maintain a sufficient balance and try again.

                    Thank you for banking with us.

                    Regards,
                    Customer Banking Services
                """
                try:
                    if Email:
                        self.Seng_msg(msg,Email,"Fund Transfer Failed – Insufficient Balance")
                    else:
                        print("emails is not found")
                except Exception as e:
                    print(f"{e}")
                
                        
                        
                
                
        except sqlite3.Error as e:
            cursor.connection.rollback()
            print(f"{e}")
        
    


# LOAN APPLY FUNCTION
    
      
        
    
         
             
    
    def Loan_Apply(self, Account_number, Amount, Method_type):
        try:
            # 1. Validate input
            if Amount <= 0:
                print("Loan amount must be greater than zero.")
                return False

            if Method_type not in ("AutoPay", "Manually", "Later"):
                print("Invalid payment method.")
                return False

            # 2. Verify account details
            self.cursor.execute("""
                SELECT Balance, Name, Email
                FROM Account
                WHERE Account_number = ?
            """, (Account_number,))

            account = self.cursor.fetchone()

            if account is None:
                print("Account does not exist.")
                return False

            Balance, Name, Email = account

            if not Email:
                print("Customer email address is not available.")

            # 3. Check existing loan
            self.cursor.execute("""
                SELECT Status
                FROM Loan
                WHERE Account_number = ?
            """, (Account_number,))

            existing_loan = self.cursor.fetchone()

            if existing_loan is not None:
                if existing_loan[0] == "Approved":
                    self.cursor.execute("""
                        UPDATE Loan
                        SET Payment_Method = ?
                        WHERE Account_number = ?
                    """, (Method_type, Account_number))

                    self.conn.commit()
                    print("Existing loan payment method updated.")
                    return True

                print("An existing loan already exists for this account.")
                return False

            # 4. Retrieve saved EMI calculation
            self.cursor.execute("""
                SELECT Monthly_pay, Total_EMI, Rate, Duration, Final_Pay
                FROM Emi_Calculator
                WHERE Account_number = ? AND Amount = ?
                ORDER BY Emi_id DESC
                LIMIT 1
            """, (Account_number, Amount))

            emi = self.cursor.fetchone()

            if emi is None:
                print("EMI calculation not found.")
                print("Calculate and save the EMI before applying.")
                return False

            Monthly_pay, Total_EMI, annual_rate, Duration, Final_Pay = emi

            if Monthly_pay is None or Monthly_pay <= 0:
                print("Invalid monthly EMI.")
                return False

            if Total_EMI is None or Total_EMI <= 0:
                print("Invalid total EMI count.")
                return False

            # 5. Prepare loan dates
            Loan_Date = datetime.now()
            Due_Date = Loan_Date + relativedelta(months=1)
            Next_Date = Due_Date

            # 6. Start database transaction
            self.cursor.execute("BEGIN")

            New_Balance = round(Balance + Amount, 2)

            # 7. Credit loan amount
            self.cursor.execute("""
                UPDATE Account
                SET Balance = ?, Isloan = ?
                WHERE Account_number = ?
            """, (New_Balance, "Yes", Account_number))

            # 8. Insert loan record
            self.cursor.execute("""
                INSERT INTO Loan (
                    Account_number,
                    Amount,
                    Monthly_Pay_EMI_Amount,
                    Total_EMI,
                    Payment_Method,
                    Duration,
                    Rate,
                    Status,
                    Date,
                    Due_Date,
                    Next_Date
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                Account_number,
                Amount,
                Monthly_pay,
                Total_EMI,
                Method_type,
                Duration,
                annual_rate,
                "Approved",
                Loan_Date.strftime("%Y-%m-%d"),
                Due_Date.strftime("%Y-%m-%d"),
                Next_Date.strftime("%Y-%m-%d")
            ))

            # 9. Record transaction
            self.cursor.execute("""
                INSERT INTO TransactionHistory
                    (Account_number, Type, Amount)
                VALUES (?, ?, ?)
            """, (Account_number, "Loan Money", Amount))

            # 10. Commit database changes
            self.conn.commit()

            # 11. Display loan details
            print("\nLoan application approved successfully.")
            print(f"Account Number: {Account_number}")
            print(f"Customer Name: {Name}")
            print(f"Loan Amount: ₹{Amount:.2f}")
            print(f"Interest Rate: {annual_rate}%")
            print(f"Monthly EMI: ₹{Monthly_pay:.2f}")
            print(f"Total EMIs: {Total_EMI}")
            print(f"Tenure: {Duration}")
            print(f"Payment Method: {Method_type}")
            print(f"Available Balance: ₹{New_Balance:.2f}")
            print(f"First EMI Due Date: {Due_Date:%Y-%m-%d}")

            # 12. Send approval email separately
            if Email:
                msg = f"""Dear {Name},

    Congratulations! Your loan application has been APPROVED.

    Your loan has been successfully approved.

    Loan Details:
    Account Number: {Account_number}
    Loan Amount: ₹{Amount:.2f}
    Interest Rate: {annual_rate}%
    Monthly EMI: ₹{Monthly_pay:.2f}
    Total EMIs: {Total_EMI}
    Tenure: {Duration}
    Payment Method: {Method_type}
    First EMI Due Date: {Due_Date:%Y-%m-%d}

    Thank you for choosing us.

    Regards,
    Loan Processing Department
    Customer Services
    """

                try:
                    sent = self.Seng_msg(
                        msg,
                        Email,
                        "Congratulations! Your Loan Application Has Been Approved"
                    )

                    if sent:
                        print(f"Approval email sent successfully to {Email}")
                    else:
                        print("Loan approved, but email delivery failed.")

                except Exception as email_error:
                    print(f"Loan approved, but email failed: {email_error}")

            else:
                print("Loan approved, but no email address is registered.")

            return True

        except sqlite3.Error as err:
            self.conn.rollback()
            print(f"Loan database error: {err}")
            return False

        except Exception as err:
            self.conn.rollback()
            print(f"Loan error: {type(err).__name__}: {err}")
            return False

            

        
            

# LOAN HISTORY FUNCTION


    def  Loan_History(self,Account_number,Pin):
        try:
            self.cursor.execute('select Balance, Name ,pin, Phone,Email from Account where Account_number=?',(Account_number,))
            Acc=self.cursor.fetchone()
            
            if Acc is None:
                print('Account does not exists')
                return
            
            Balance,Name,pin,phone,Email=Acc

            if Pin !=pin:
                print("Pin Account Is Invalid")
                return
            


            print(f"Account number :{Account_number}")
            print(f'Name of Customer :{Name}')

            self.cursor.execute('select Amount,Date from Loan where Account_number=? ',(Account_number,))
            loan=self.cursor.fetchall()
            if loan is None:
                print('NO Loan History for this Account ')
                return
            
            
            history=[]
            for Amount,Date in loan:
                history.append(f"Date: {Date}  Amount: ₹{Amount}")

        
         

            message = f"""
            ==============================
                LOAN HISTORY
            ==============================
            Account Number : {Account_number}
            Account Holder : {Name}

            {history}

            Available Balance : ₹{Balance}

            Thank you for banking with us.
            ==============================
            """
            sent=self.Seng_msg(message,Email,"LOAN HISTORY")

         
            if  not sent:
                print(f'failed  to send msg on {Email} number')
                return
            print(f'msg has been sent on {Email}')
        except sqlite3.Error as e:
            print(f"{e}")




#  DELETE ACCOUNT FUNCTION 


         
    
    def Delete_Account(self, Account_number, Key):
            try:
                # 1. Fetch account details
                self.cursor.execute("""
                    SELECT Name, Email, Phone, PIN
                    FROM Account
                    WHERE Account_number = ?
                """, (Account_number,))

                dele = self.cursor.fetchone()

                if dele is None:
                    print("Account number does not exist.")
                    return False

                Name, Email, phone, pin = dele

                # 2. Verify credentials
                phone = str(phone).strip()
                pin = str(pin).strip()
                Key = str(Key).strip()

                if len(Key) == 10 and Key == phone:
                    print("Phone number verified.")

                elif len(Key) == 4 and Key == pin:
                    print("PIN verified.")

                else:
                    print("Invalid credentials.")
                    return False

                # 3. Start database transaction
                self.cursor.execute("BEGIN")

                # 4. Save deleted account details
                self.cursor.execute("""
                    INSERT INTO Deleted_Account
                    (Account_number, Name, Email, Phone)
                    VALUES (?, ?, ?, ?)
                """, (Account_number, Name, Email, phone))

                # 5. Delete active account
                self.cursor.execute("""
                    DELETE FROM Account
                    WHERE Account_number = ?
                """, (Account_number,))

                # 6. Commit database changes
                self.conn.commit()

                print("\nAccount has been successfully deleted.")

                # 7. Send account closure notification
                if Email:
                    msg = f"""Dear {Name},

                    Your account closure request has been successfully processed.

                    We confirm that your bank account has been permanently closed.

                    Account Details:
                    Account Number: {Account_number}
                    Account Holder: {Name}
                    Status: Successfully Closed

                    Thank you for banking with us.

                    Regards,
                    Customer Relationship Department
                    """

                    try:
                        sent = self.Seng_msg(
                            msg,
                            Email,
                            "Confirmation of Bank Account Closure"
                        )

                        if sent:
                            print(f"Closure notification sent to {Email}")
                        else:
                            print("Account deleted, but email notification failed.")

                    except Exception as email_error:
                        print(f"Account deleted, but email failed: {email_error}")

                else:
                    print("Account deleted, but no registered email was found.")

                return True

            except sqlite3.Error as err:
                self.conn.rollback()
                print(f"Database error: {err}")
                return False

            except Exception as err:
                self.conn.rollback()
                print(f"Error: {type(err).__name__}: {err}")
                return False

            

        #  GET CUSTOMER WHOSE LOAN IS APPROBED 



    def GetCustomers(self,Account_number,Amount):
        self.cursor.execute('select Balance from Loan where Account_number=?',(Account_number,))
        Balance=self.cursor.fetchone()

        
        loan_date = datetime.strptime(Balance[0], "%Y-%m-%d")
        New_Date=loan_date+relativedelta(month=1)

        scheduler.add_job(
        self.DeductAmount,
        trigger="date",
        run_date=New_Date,
        args=[Account_number, Amount]
    )

        print("AutoPay activated")
        print("Account:", Account_number)
        print("EMI:", Amount)
        print("Next EMI:", New_Date)


##
#   DEDUCT AMOUNT FUNCTION
##
    
           
    def DeductAmount(self, Account_number, Amount):

        self.cursor.execute('select Payment_Method from Loan where Account_number=?',(Account_number,))
        row=self.cursor.fetchone()

        ## Check account

        if  row is None:
            print("Account does not exists  ")
            return


        ## check Autopay 

        self.cursor.execute(
            "select Payment_Method from Loan where Account_number=?",(Account_number,)

        )
        row=self.cursor.fetchone()

        Payment_Method=row[0]

        if Payment_Method=="AutoPay":
            

            ## check EMi Due Date is today or not

            self.cursor.execute(
                "select Due_Date from Loan where Account_number=?",(Account_number,)
            )

            Due_Date=row[0]
            Current_date=datetime.today().date()
            New_EMI_Date=Current_date+timedelta(days=30)

            if Due_Date.date()==Current_date:  

                ## check balance 

                    self.cursor.execute(
                        "select Balance from Account where Account_number=?",(Account_number,)
                    ) 

                    row=self.cursor.fetchone()
                    Balance=row[0]

                    self.cursor.fetchone(
                        "select Monthly_Emi from Loan where Account_number=?",(Account_number,)

                    )
                    row=self.cursor.fetchone()
                    Monthly_Emi=row[0]
                    if  Balance>Monthly_Emi:

                        if Amount<0:
                            print("insufficient Amount")
                            return
                        
                        New_Balance=Balance-Monthly_Emi

                        ## updating the Account Balance after monet dudcuted
                        self.cursor.execute(
                            "update Account set Balance=? where Account_number=?",(Account_number,New_Balance)
                        )

                        ## insert into the transectionHistoy

                        self.cursor.execute(
                            "insert into TransectionHistory (Account_number,Type,Amount,Date) values(?,?,?,?)",(Account_number,"EMI Payment",Amount,Due_Date)
                        )

                        ## upadating the next for the emi 

                        self.cursor.execute(
                            "update Loan set New_Date=? where Account_number=?",(Account_number,New_EMI_Date)
                        )
                        
 
                    else:
                        print("insufficinet balace ")
                        
                        

        elif Payment_Method=="Manually":  

            self.cursor.execute('select Phone,Amount,Due_Date, from Loan where Account_number=?',(Account_number))
            row=self.fetchone()
            Phone,Due_Date=row


            send=py.sendwhatmsg_instantly()

           
                 
        if Payment_Method=="Later":
            Msg_date=Due_Date+timedelta(days=30)

            msg=    f"""
                Dear {Name},

                🔔 **AutoPay Reminder**

                Your loan EMI of **₹{Amount}** is due on **{Due_Date}**.

                You previously chose to set up AutoPay later. To avoid missing your EMI payment, please set up **AutoPay** before the due date.

                **Account Number:** {Account_number}
                **EMI Amount:** ₹{Amount}
                **Due Date:** {Due_Date}

                Please ensure sufficient balance is available in your account.

                Thank you for banking with us.
                **SBI Bank**
 
                """
            sent=self.Seng_msg(msg,Email,"*AutoPay Reminder")
            if msg is not send:
                  print("Encountred some challenges during sending the msg in , to set autopay reminder  ")
                  return
            else:
                print("msg have been send on linek number ")            

        
         
         
        self.conn.commit()

        print(f"EMI ₹{Amount} deducted")
        print(f"Remaining balance: ₹{New_Balance}")


    def AutoPay(self,Account,Amount):
        scheduler.add_job(
            self.GetCustomers,
            'interval',
            second=6
        )

        scheduler.add_job(
            self.DeductAmount,
            'interval',
            second=5

        )
        self.scheduler.start()
    

    
    
    def Loan_Payment(self, Account_number):
        
        try:
        # 1. Verify that the loan exists
            self.cursor.execute("""
                SELECT Amount, Monthly_Pay_EMI_Amount, Total_EMI,
                 Payment_Method, Status
                FROM Loan
                WHERE Account_number = ?
            """, (Account_number,))

            loan = self.cursor.fetchone()

            if loan is None:
                print("No loan exists for this account.")
                return False

            Loan_Amount, Monthly_EMI, Remaining_EMIs, Method, Status = loan

            if Status != "Approved":
                print("This loan is not approved.")
                return False

            if Remaining_EMIs is None or Remaining_EMIs <= 0:
                print("All EMIs have already been paid.")
                return False

            if Monthly_EMI is None or Monthly_EMI <= 0:
                print("Invalid EMI amount.")
                return False

            # 2. Verify the account balance
            self.cursor.execute("""
                SELECT Name,Balance,Email
                FROM Account
                WHERE Account_number = ?
            """, (Account_number,))

            account = self.cursor.fetchone()

            if account is None:
                print("Bank account does not exist.")
                return False

            Name,Balance,Email = account

            if Balance < Monthly_EMI:
                Message=f"""
                Dear Customer,
                We regret to inform you that your recent loan EMI payment could not be processed due to insufficient funds in your bank account.

                We request you to maintain the required balance and retry the payment at the earliest to avoid any applicable late payment charges or penalties.

                For assistance, please contact our customer support team or visit your nearest branch.

                Thank you for your cooperation.
                
                Balance Is :{Balance}
                Montlhy Emi Amount IS :{Monthly_EMI}
                Date :{date}
                loan Last Date is :{date+datetime(date.year,date.month,date.day+5)}

                Regards,  
                Loan Payment & Recovery Department  
                Customer Support"""
                
                try:
                        sent=self.Seng_msg(Message,Email,"Failed Loan Payment ")
                        if sent:
                            print(f"sent {Email}")
                        else:
                            print(f"failed sent {Email}")
                        return False
                except Exception as e:
                    print(f"{e}") 
                    

            # 3. Calculate the payment and remaining installments
            New_Balance = round(Balance - Monthly_EMI, 2)
            Remaining_Amount = round(
                Monthly_EMI * (Remaining_EMIs - 1), 2
            )
            New_Remaining_EMIs = Remaining_EMIs - 1

            # 4. Update account balance
            self.cursor.execute("""
                UPDATE Account
                SET Balance = ?
                WHERE Account_number = ?
            """, (New_Balance, Account_number))

            # 5. Record payment
            self.cursor.execute("""
                INSERT INTO Loan_Payment
                    (Account_number, Amount, Paid_Amount,
                    Rest_Amount,Date,EMI_Status)
                VALUES (?, ?, ?, ?, ?,?)
            """, (
                Account_number,
                Loan_Amount,
                Monthly_EMI,
                Remaining_Amount,
                date.today(),
                "Completed" 
            ))

            # 6. Record loan history
            self.cursor.execute("""
                INSERT INTO Loan_History
                    (Account_number, Amount, Total_EMI,
                    Filled_EMI, Rest_EMI, Status)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                Account_number,
                Loan_Amount,
                Remaining_EMIs,
                1,
                New_Remaining_EMIs,
                "Completed" if New_Remaining_EMIs == 0 else "In Progress"
            ))

            # 7. Update the remaining installment count
            self.cursor.execute("""
                UPDATE Loan
                SET Total_EMI = ?
                WHERE Account_number = ?
            """, (New_Remaining_EMIs, Account_number))

            # 8. Record transaction history
            self.cursor.execute("""
                INSERT INTO TransactionHistory
                    (Account_number, Type, Amount)
                VALUES (?, ?, ?)
            """, (Account_number, "Loan EMI Payment", Monthly_EMI))

            self.conn.commit()
            
            Message=f"""
                Dear {Name},

                We are pleased to inform you that your loan payment has been successfully received and processed.

                Your recent payment has been updated in our records. You can view your updated loan balance, payment history, and remaining EMI details through our official mobile banking application or internet banking portal.

                Thank you for choosing us.
                Balance:{New_Balance}
                EMI Paid  :{Monthly_EMI}
                EMIs remaining:{New_Remaining_EMIs}
                Remaning Amount:{Remaining_Amount}
                
                
                Regards,
                Loan Services Department
                Customer Support
            """
            
            sent=self.Seng_msg(Message,Email,"Loan Payment Successful – Payment Confirmation")
            if sent:
                print(f"sent {Email}")
            else:
                print(f"failed {Email}")

        except sqlite3.Error as e:
          cursor.connection.rollback()
          print(f"{e}")
          
          
            
            


    def EMI_Calculate_for_view(self,Account_number,Amount,annual_rate,year):  
        
        months = year * 12
        monthly_rate = annual_rate / 12 / 100

        if months % 12 == 0:
            Duration = f"{months // 12} Year(s)"
        else:
            Duration = f"{months} Month(s)" 


            
        Pay_Amount = (
            Amount * monthly_rate * (1 + monthly_rate) ** months
        ) / (
            (1 + monthly_rate) ** months - 1
        )

        Final_amount=round((Pay_Amount*months),2)
        tax_amount=round((Final_amount-Amount),2)
        print(f"\nEntered Amount:{Amount}")
        print(F"Entered Rate :{annual_rate}")
        print(f"Monthly EMI : ₹{Pay_Amount:.2f}")
        print(f"Total EMI Count : {months}")
        print(f"Final Amount :{Final_amount}")
        print(f"Tax Amount :{tax_amount}")
        a='..'
        
        
        saved=self.cursor.execute(
            """insert into Emi_Calculator(
            Account_number,
            Amount,
            Rate,
            Monthly_pay,
            Total_EMI,
            Tax_Amount,
            Final_Pay
             )values( ?,?,?,?,?,?,?) """,(Account_number,Amount,annual_rate,Pay_Amount,months,tax_amount,Final_amount)
             
        )
        
        if saved:
            self.cursor.execute('select Account_number from Emi_Calculator where Account_number=?',(Account_number,))
            r=self.cursor.fetchone()
            if r is not None:
                print(f"saved calculation {r}")
                
            else:
                print("failed")
        else:
            print("not saved")
        
        
        self.conn.commit()
        




    
    
    
    def EMI_Calculator(self, Account_number, Amount, annual_rate, year):
        try:
            # 1. Validate inputs
                if Amount <= 0:
                    print("Loan amount must be greater than zero.")
                    return False

                if annual_rate < 0:
                    print("Interest rate cannot be negative.")
                    return False

                if year <= 0:
                    print("Loan tenure must be greater than zero.")
                    return False

                # 2. Verify that the account exists
                self.cursor.execute(
                    "SELECT Account_number FROM Account WHERE Account_number = ?",
                    (Account_number,)
                )

                if self.cursor.fetchone() is None:
                    print("Account does not exist.")
                    return False

                # 3. Calculate EMI
                months = year * 12
                monthly_rate = annual_rate / 1200

                if monthly_rate == 0:
                    Monthly_pay = Amount / months
                else:
                    factor = (1 + monthly_rate) ** months
                    Monthly_pay = Amount * monthly_rate * factor / (factor - 1)

                Monthly_pay = round(Monthly_pay, 2)
                Final_Pay = round(Monthly_pay * months, 2)
                Interest_Amount = round(Final_Pay - Amount, 2)
                Duration = f"{year} Year(s)"

                # 4. Save the EMI calculation

                try:
                    self.cursor.execute(
                        """
                        INSERT INTO Emi_Calculator (
                            Account_number, Amount, Rate, Monthly_pay, Total_EMI,
                            Tax_Amount, Final_Pay, Duration, Date
                        )
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            Account_number,
                            Amount,
                            annual_rate,
                            Monthly_pay,
                            months,
                            Interest_Amount,
                            Final_Pay,
                            Duration,
                            date.today().isoformat(),   # text like "2026-10-26"
                        ),
                    )
                    self.conn.commit()

                    if self.cursor.rowcount == 1:       # real check that a row was inserted
                        print("Calculation has been saved.")
                    else:
                        print("Calculation was not saved.")

                except sqlite3.Error as err:
                    self.conn.rollback()
                    print(f"Could not save the calculation: {err}")
                    return False
                self.conn.commit()
        
    
                print("got the error")

                    # 5. Display the result
                print("\nEMI calculation saved successfully. siddharth singhania")
                print(f"Account Number: {Account_number}")
                print(f"Loan Amount: ₹{Amount:.2f}")
                print(f"Annual Interest Rate: {annual_rate}%")
                print(f"Monthly EMI: ₹{Monthly_pay:.2f}")
                print(f"Total EMI Count: {months}")
                print(f"Total Interest: ₹{Interest_Amount:.2f}")
                print(f"Final Payable: ₹{Final_Pay:.2f}")
                print(f"Tenure: {Duration}")
    
    

        except sqlite3.Error as err:
                    self.conn.rollback()
                    print(f"EMI database error: {err}")
                    return False

        except (ValueError, TypeError, OverflowError) as err:
                    self.conn.rollback()
                    print(f"EMI calculation error: {err}")
                    return False

            
        
                
        
    
    def EMI_History(self,Account_number):
        try:
                self.cursor.execute('select Account_number,Email from Loan where Account=? ',(Account_number,))
                hist=self.cursor.fetchall()
                Account_number,Email=hist
                
                if Account_number is None:
                    print("Account Does not exixts in the Loan History table or there is no Loan History  of this Account ,loan has't been taken by this Account so")
                    return
                

                self.cursor.execute(
                    '''
                    select Ac.Name,L.Account_number,.LH.Amount,LH.Pay_Amount,Em.Rate,LH.Date
                    from Loan L 
                    left join Account as Ac
                    left join Loan_History as LH
                    left join EMI_Calculator as Em
                    on L.Account_number=A.Account_number
                    on A.Account_number=LH.Account_number
                    on LH.Account_number=Em.Account_number
                    '''
                )
                view=self.fetchall()

                for views in view:
                    print(f"Name of Customer :{view[0]}")
                    print(f"Account number :{view[1]}")
                    print(F"Amount :{view[2]}")
                    print(f"Payment :{view[3]}")
                    print(f"Rate :{view[4]}")
                    print(f"Payment Date :{view[5]}")
                    
                msg=f"""Dear {view[0]},

                    Your Loan EMI Payment History is now available.

                    You can review your EMI payment records, including payment dates, transaction status, outstanding loan balance, and remaining installments.

                    For your convenience, please log in to your bank's official mobile banking application or internet banking portal to access your EMI statement.

                    Thank you for banking with us.

                    Regards,
                    Loan Services Department
                    Customer Support"""
                sent=self.Seng_msg(msg,Email,"Your Loan EMI Payment History – Statement Available")
                if sent:
                    print(f"sent to {Email}")
                else:
                    print(f"failed to sent {Email}")
                    
        except sqlite3.Error as e:
            cursor.connection.rollback()
            print(f"{e}")
            
     
        
             
    
    




            



bank=Bank(conn)


while True:
    try:
        print("\n1: Open Account " 
        "\n2: Deposit Amount " 
        "\n3: Withdraw Amount " 
        "\n4: Check Balance " 
        "\n5: Check History  "
        "\n6: View Details  " 
        "\n7: Loan" 
        "\n8: Loan_payment_Manually"
        "\n9: Loan History " 
        "\n10: Transfer Amount " 
        "\n11: Loan History  " 
        "\n12: password Changed " 
        "\n13: Delete Account " 
        "\n14: Emi Calculator"
        "\n15: EMI History"
        "\n16: Exit")

        ch=int(input("Enter your Choice"))

        if ch==16:
            print("Service Ending.....")
            break

        elif ch==1:
            print("======= OPEMING ACCOUNT TABLE =========")

            Name=input("Enter your Name")
            Pin=int(input("Generate your Account pin"))
            Amount=int(input("Enter Opening Amount"))
            Phone=int(input("enter your phone number"))
            Email=input("Enter your valid/Active Email ID")
            bank.Open_Account(Name,Pin,Amount,Phone,Email)
            
        elif ch==2:
            print("=======DEPOSIT  AMOUNT TABLE =========  ")

            Account_number=int(input("Enter your Account number"))
            Amount=float(input("Enter the Amount you want to Deposit"))
            Pin=int(input("Enter Account pin"))
            bank.Deposit(Account_number,Amount,Pin)

        elif ch==3:
            print("=======WITHDRAW AMOUNT TABLE =========  ")

            Account_number=int(input("Enter your Account number"))
            Amount=float(input("Enter the Amount you want to Withdraw "))
            Pin=int(input("Enter Account pin"))
            bank.Withdraw(Account_number,Amount,Pin)

        elif ch==4:
            print("======= CHECK BANK BALANCE TABLE  =========  ")

            Account_number=int(input("Enter your Account number"))             
            Pin=int(input("Enter Account pin"))
            bank.Check_Balance(Account_number,Pin)

        elif ch==5:
            print("======= CHECK TRANSECTION HISTORY TABLE =========  ")

            Account_number=int(input("Enter your Account number"))
            Pin=int(input("Enter Account pin"))
            bank.Check_History(Account_number,Pin)

        elif ch==6:
            print("=======  CHECK BANK DETAILS TABLE  =========  ")

            Account_number=int(input("Enter your Account number"))
            Pin=int(input("Enter Account pin"))
            bank.Check_Details(Account_number,Pin)

         
        elif ch == 7:

            print("======= LOAN TABLE =======")

            try:
                Account_number = int(input("Enter your Account Number: "))
                Amount = float(input("Enter Loan Amount: "))
                year = int(input("Enter Loan Tenure (Years): "))

                if Amount <= 0:
                    print("Loan amount must be greater than zero.")
                    continue

                if year < 1:
                    print("Loan tenure must be at least 1 year.")
                    continue

                month = year * 12

                while True:

                    # Calculate EMI for different interest rates
                    rates = [5, 10, 15, 20]
                    emi_details = {}

                    for rate in rates:

                        monthly_rate = (rate / 100) / 12

                        monthly_emi = (
                            Amount * monthly_rate *
                            (1 + monthly_rate) ** month
                        ) / (
                            (1 + monthly_rate) ** month - 1
                        )

                        final_amount = monthly_emi * month
                        interest = final_amount - Amount

                        emi_details[rate] = (
                            monthly_emi,
                            final_amount,
                            interest
                        )

                    # Display EMI options
                    for index, rate in enumerate(rates, start=1):

                        monthly_emi, final_amount, interest = emi_details[rate]

                        print(
                            f"{index}. {rate}% Interest | "
                            f"Loan: ₹{Amount:.2f} | "
                            f"Interest: ₹{interest:.2f} | "
                            f"Final Pay: ₹{final_amount:.2f} | "
                            f"Monthly EMI: ₹{monthly_emi:.2f}"
                        )

                    print("5. Custom Interest Rate")
                    print("6. Exit from this EMI Rate")

                    ch = int(input("Choose EMI Rate: "))

                    if ch == 6:
                        print("Exiting EMI rate menu...")
                        break

                    elif ch in (1, 2, 3, 4):
                        annual_rate = rates[ch - 1]

                    elif ch == 5:

                        annual_rate = float(
                            input("Enter Custom Interest Rate (%): ")
                        )

                        if annual_rate < 5:
                            print("Interest rate must be at least 5%.")
                            continue

                    else:
                        print("Invalid Choice.")
                        continue

                    # Payment method selection
                    print("\n1. AutoPay")
                    print("2. Manually")
                    print("3. Later")
                    print("4. Exit")

                    choice = int(input("Enter Your Choice: "))

                    if choice == 1:
                        Method_type = "AutoPay"

                    elif choice == 2:
                        Method_type = "Manually"

                    elif choice == 3:
                        Method_type = "Later"

                    elif choice == 4:
                        print("Exiting payment selection...")
                        continue

                    else:
                        print("Invalid payment choice.")
                        continue

                    # Save EMI calculation
                    saved = bank.EMI_Calculator(
                        Account_number,
                        Amount,
                        annual_rate,
                        year
                    )

                    if not saved:
                        print("EMI calculation could not be saved.")
                        continue

                    print("EMI calculation saved successfully.")

                    # Apply loan
                    applied = bank.Loan_Apply(
                        Account_number,
                        Amount,
                        Method_type
                    )

                    if applied:
                        print("Loan Applied Successfully.")
                        break
                    else:
                        print("Loan application failed.")

            except ValueError:
                print("Please enter valid numeric values.")

        elif ch==8:
            Account_number=input("Enter your Account number ")
            bank.Loan_Payment(Account_number)

       
        elif ch==9:
            print("======= LOAN History TABLE  =========  ")

            Account_number=int(input("Enter your Account number"))
            Pin=float(input("Enter Pin Account"))
            bank.Loan_History(Account_number,Pin)
             
        elif ch==10:
            print("=======  Transfer Amount Function =========  ")

            Account_number=int(input("Enter your Account number"))
            Pin=int(input("Enter Account pin"))
            bank.Transfer_Amount(Account_number,Pin)
            
        elif ch==11:
            print('======Loan Histort Function')

            Account_number=int(input('Enter your Account Number'))
            Pin=int(input('Enter your Pin Number'))
            bank.Loan_History(Account_number,Pin)

        elif ch==12:
            print('===password Changed Function')
            Account_number=int(input("Enter your Account number"))
            Phone=input("enter yout phone number")
            bank.password_changed(Account_number,Phone)
            

        elif  ch==13:
            print("====Delete Account Function====")
            try:
                Account_number=int(input("Enter your Account  number"))             
            
                print("\n1:DO you Have Phone number right now \n2: Do you have Old Pin Number")
                ch=int(input("Enter your choice"))
                while True:
                    if ch==1:
                        Key=input('Enter your Account lined phone number')
                        bank.Delete_Account(Account_number,Key)
                    elif ch==2:
                        Key=int(input("Enter your old Pin number"))
                        bank.Delete_Account(Account_number,Key)
                    else:
                        print("Invalid Choice ")
            except sqlite3.Error as err:
                    print(f"{err}")
                    

        else:
            print("Invalid Choice ")

    except sqlite3.Error as err:
            print(f"{err}")

    if  ch==14:
        Account_number=int(input("enter the Account number"))
        Amount=float(int(input("Enter the Amount")))
        year = int(input("Enter Loan Tenure (Years): "))
        annual_rate=float(int(input("Enter the EMi Rate")))
        

        if year < 1:
            print("Loan tenure must be at least 1 year.")
            continue
        
        
        # EMI Calculation      
        bank.EMI_Calculate_for_view(Amount,Amount,annual_rate,year)
         

print("Connection has been Closed....... ")

# Save changes
conn.commit()
conn.close  


if  conn.close is  True:
    print("Connection has been closed ")
    exit
else:
    print("Still Running .......")



        
 