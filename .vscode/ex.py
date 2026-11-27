import sqlite3
import os
import random as rnd
import pywhatkit as py
from datetime import datetime, timedelta
#from twilio.rest import Client
import smtplib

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
""""
connection =smtplib.SMTP("smtp.gmail.com",587)
connection.startis()

 

connection.login(user=Email, password=Password)
connection.sendmail(from_addr=Email,to_addrs=)
"""""



 

  


class Bank:
    def __init__(self,conn):
        self.conn=conn         
        self.cursor=conn.cursor()
        """self.Bank_sid=Bank_sid
        self.Bank_Auth=Bank_Auth"""

        #self.client=Client(self.Bank_sid,self.Bank_Auth)
            

    def Open_Account(self,Name,Pin,Amount,Phone,Email):
        
        while True:
            Account_number=rnd.randint(1111,9999)
            self.cursor.execute('select Date from Account where Account_number=?',(Account_number,))
            row=self.cursor.fetchone()
            Date=row[0]

            if not self.cursor.fetchone():
                break
         
        self.cursor.execute('INSERT INTO Account(Account_number,Name,Pin,Balance,Phone,Email) values(?,?,?,?,?,?)', (Account_number,Name,Pin,Amount,Phone,Email))
        self.cursor.execute('Insert into TransactionHistory (Account_number,"Type",Amount) values(?,?,?)',(Account_number,"Openining Amount ",Amount))
        self.conn.commit()
        print("Account Sucessfully Created ")
        print(F"Account number is :{Account_number}")
        print(F"Balance :{Amount} ")
        print(f"Phone number :{Phone}")

        msg=f"""Dear Customer {Name} 
                Your has been Opened Successfully {Date}
                On Amount {Amount} ,we are hoping for You will Meet your Satisfaction being Enagaged with Us 
                Bank State Bank Of India (SBI) """
        Phone="+91"+Phone

        send=py.sendwhatmsg_instantly(Phone,msg,wait_time=10,tab_close=False,close_time=10)
        if not send:
                print("failed to send Msg   on linked Phone number")
                return
        else:
                print("Msg Has been sent on Linked Phone number ")
              

        return Account_number
    

    def Deposit(self,Account_number,Amount,Pin):
        self.cursor.execute('select Name,Balance,pin,Phone,Date from Account where Account_number=?',(Account_number,))
        row=self.cursor.fetchone()

        if  row is None:
            print("Account does not exists ")
            return
        
        
        Name,Balance,pin,Phone,Date=row

        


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
        

        Phone="+91"+Phone
        
       
        message=f"""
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

        send=py.sendwhatmsg_instantly(Phone,message,tab_close=10,wait_time=10,close_time=3)

        try:
            if not send:
                print("failed to send Msg   on linked Phone number")
                return
            else:
                print("Msg Has been sent on Linked Phone number ")
        except sqlite3.Error as err:
            print(f"{err}")
            
        
         
    def Withdraw(self,Account_number,Amount,Pin):

        self.cursor.execute('select Name, Balance ,Phone,pin ,Date from Account where Account_number=?',(Account_number,))
        row=self.cursor.fetchone()
        if  not row:
            print("Account does not existss")
            return 
        
        Name,Balance,Phone,pin,Date=row
        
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

            Phone="+91"+Phone

                
        
        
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

        send=py.sendwhatmsg_instantly(Phone,message,tab_close=10,wait_time=10,close_time=3)

        try:
            if not send:
                print("failed to send Msg   on linked Phone number")
                return
            else:
                print("Msg Has been sent on Linked Phone number ")
        except sqlite3.Error as err:
            print(f"{err}")
            
            
    def Check_Balance(self,Account_number,Pin):
        self.cursor.execute('Select Balance,Name,pin,Phone from Account where Account_number=?',(Account_number,))
        row=self.cursor.fetchone()
        if not row:
            print("Account does not exists")
            return
        Balance,Name,pin,Phone=row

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
        Phone="+91"+Phone

        send=py.sendwhatmsg_instantly(Phone,message,wait_time=10,tab_close=False,close_time=3)
        try:
            if not send:
                print("failed to send Msg   on linked Phone number")
                return
            else:
                print("Msg Has been sent on Linked Phone number ")
        except sqlite3.Error as err:
            print(f"{err}")
            
    

    def Check_History(self,Account_number,Pin):
        self.cursor.execute('Select Name ,Balance, pin,Phone from Account where Account_number=?',(Account_number,))
        row=self.cursor.fetchone()
        if not row:
            print("Account Does not Exists")
            return         
        Name,Balance,pin,Phone=row
        if Pin !=pin:
            print('invalid pin Number')
            return
        self.cursor.execute('select Type, Amount, Date from TransactionHistory where Account_number=? order by Date',(Account_number,))
        tra=self.cursor.fetchone()

        Type,Amount,Date=tra

        if not tra:
            print("No Transection History ")
            return
        
        print(f"{Type} | ₹{Amount} | {Date}")

        message=f"""
                ==============================
                    TRANSACTION HISTORY
                ==============================
                Transaction Type : Deposit
                Account Number   : {Account_number}
                Account Holder   : {Name}
                Amount           : +₹{Amount}
                Date & Time      : {Date}
                Available Balance: ₹{Balance}
                Status           : SUCCESS
                =============================="""
        Phone="+91"+Phone
        send=py.sendwhatmsg_instantly(Phone,message,wait_time=10,tab_close=False,close_time=3)
        try:
            if not send:
                print("failed to send Msg   on linked Phone number")
                return
            else:
                print("Msg Has been sent on Linked Phone number ")
        except sqlite3.Error as err:
            print(f"{err}")
            

        


    def Check_Details(self,Account_number,Pin):
        self.cursor.execute('select Name,Balance, Account_number ,pin ,Date from Account where Account_number=?',(Account_number,))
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
        


        

    
    def password_changed(self,Account_number,phone):
        
        self.cursor.execute('select Phone,Email,Date from Account  where Account_number=?',(Account_number,))
        row=self.cursor.fetchone()
        
        if row is None:
            print('Account does not exists ')
            return
         
        Phone_nu,Email,Date=row
         
        print("Phone number is Verified")
        #Phone="+91"+Phone
        
        otp = rnd.randint(1000, 9999)

        subject = "Password Change OTP"

        message = f"""
        Your OTP is {otp}.

        Do not share this OTP with anyone.

        Date: {Date}
        """
        full_msg=f"{subject}\n\n{message}"
        Phone_counrycode=" +91 "+Phone_nu
         
        try:
            py.sendwhatmsg_instantly(
                Phone_counrycode,
                full_msg,                 
                close_time=10,
                wait_time=10,
                tab_close=10
            )

            print("OTP sent successfully on whats App.")

        except sqlite3.Error as err:
            print("Failed to serrd OTP.")
            print(f"{err}")
            return

        Op = input("Enter the OTP sent to your email: ")

        if not (Op.isdigit() and len(Op) == 4):
            print("OTP must be exactly 4 digits.")
            return

        Op = int(Op)

        if Op != otp:
            print("Invalid OTP")
            return

        print("OTP verified successfully.")

        """try:
             message=self.client.messages.create(
             body=f"Your Otp is :{otp} for Alter the Password Don't share it with anyone",
             from_="+919258577304",
             to=Phone)

             print("Otp sent on your number Sucessfully")

        except  sqlite3.Error  aserr:
            print(F" err}")
            print("faild to send Otp ")
            return"""
         
        """if  send is None:
            print("Failed to send Otp on Email")
            return """
        
        print("Otp have been Sent Sucessfully On Whatsapp ")
        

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
 

        
    #def Password_changed(self,Account,Phone):

    def Transfer_Amount(self,Account_number,Pin):
        self.cursor.execute('select Balance ,pin ,Phone,Date from Account where Account_number=?',(Account_number,))
        sender=self.cursor.fetchone()


        if sender is None:
            print('your Account number is Invalid Enter Valid ')
            return
        
        sender_balance,pin,Phone,Date=sender
        
        if Pin!=pin:
            print('Invalid Pin Number')
            return


        
        Receiver_Account=int(input("Enter Receiver Account number"))
        Amount=float(input("Enter Amount you to Transfer "))

        if Amount<=0:
            print("Invalid Amount")
            return 
        
        self.cursor.execute('select Balance, Phone from Account where Account_number=?',(Receiver_Account,))
        receiver=self.cursor.fetchone()

        if receiver is None:
            print('Receiver Account Not Found')
            return
        
        Receiver_Balance=receiver[0]

        if sender_balance>=Amount:
            Sender_remaning_balance=sender_balance-Amount
            Receiver_Balance+=Amount

            self.cursor.execute('Update Account set Balance=? where Account_number=?',(Sender_remaning_balance,Account_number))

            self.cursor.execute('Update Account set Balance=? where Account_number=?',(Receiver_Balance,Receiver_Account) )

            self.cursor.execute('insert into TransactionHistory (Account_number,Type,Amount,Reference_Account) values(?,?,?,?)',(Account_number,"Sent Money",Amount,Receiver_Account))

            self.cursor.execute('insert into TransactionHistory (Account_number,Type,Amount,Reference_Account) values(?,?,?,?)',(Receiver_Account,"Receive Money",Amount,Account_number))

            self.conn.commit()

            print(f"Money Transfer {Amount} Into Account number :{Receiver_Account}")
            print(f"Sender Balance is :{Sender_remaning_balance}")
            print(f'Receiver Balance is :{Receiver_Balance} ')
            
            message={f"Dear Customer, ₹{Amount} has been successfully transferred  from your account to Account No. {Receiver_Account} on {Date}  Available Balance: {Sender_remaning_balance} Thank you for banking with us."}

            Phone="+91"+Phone
            send=py.sendwhatmsg_instantly(Phone,str(message),wait_time=10,close_time=10)

            

        else:
            print('Insufficient Balance ')
    

 
    def Loan_Apply(self,Account_number,Amount):
        self.cursor.execute('select Balance,Name,Phone ,Date from Account where Account_number=?',(Account_number,))
        row=self.cursor.fetchone()

        Balance,Name,Phone,Date=row  

        if  row is None:
            print("Invalid Account Number")
            return 

        if len(Phone)!=10:
            print("invalid Phone number ")
            return
        

         
        
 
        try:
            if Balance>Amount:
                Balance+=Amount
                self.cursor.execute('Update Account set Balance=? where Account_number=?',(Balance,Account_number,))            
                  
 
             
                self.cursor.execute('select Final_Pay,Rate,Duration,Monthly_pay from Emi_calculator where Account_number=?',(Account_number,))
                loan=self.cursor.fetchone()                  
    
                Final_Pay,Rate,Duration,Monthly_pay=loan
    
                self.cursor.execute('insert into Loan (Account_number,Amount,Date,Duration,Pay_Amount,Rate) values(?,?,?,?,?,?)',(Account_number,Amount,Date,Duration,Final_Pay,Rate))
                    
                self.cursor.execute('insert into TransactionHistory (Account_number,Type,Amount) values(?,?,?)',(Account_number,"Loan Money",Amount))
                self.conn.commit()
            else:
                print('Loan is Denied consiquntly to low Balance ')       

        except sqlite3.Error  as err:
            print(f"{err}")
         
        
        Phone='+91'+Phone    

        msg=f"""Dear {Name}

            Congratulations! Your loan application has been approved. 

            Loan Details:

            Account Number {Account_number}
            Approved Amount: {Amount}
            Interest Rate: {Rate}% per annum
            Tenure: {Duration}  
            Monthly EMI: {Monthly_pay}
             

            The approved loan amount has been credited to your registered bank account. Your first EMI is due on {Monthly_pay}.

            Thank you for choosing our banking services. For any queries, please contact our customer support.

            Regards,
            Loan Department
            SBI Bank"""


        py.sendwhatmsg_instantly(Phone,msg,wait_time=10, tab_close=False,close_time=10)

         
         

    def  Loan_History(self,Account_number,Pin):
        self.cursor.execute('select Balance, Name ,pin, Phone from Account where Account_number=?',(Account_number,))
        Acc=self.cursor.fetchone()
        
        if Acc is None:
            print('Account does not exists')
            return
        
        Balance,Name,pin,phone=Acc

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

        phone="+91"+phone
         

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

        send=py.sendwhatmsg_instantly(phone,message,wait_time=10,tab_close=False,close_time=3)
        if   not send:
            print('failed  to send msg on phone number')
            return
        print('msg has been sent on phone number')

         
    def Delete_Account(self,Account_number,Key):

        self.cursor.execute('select Name,Email,Phone,Pin from Account where Account_number=?',(Account_number,))
        dele= self.cursor.fetchone()
        
        if Account_number is None:
            print("Account number does not exists ")
            return

        Name,Email,phone=dele
        
        try:
            
            if len(Key)==10 & Key==phone:
                print("Valid phone number")
                        
            elif  len(Key)==4 & Key==Pin:
                print("Valid pin")
            else:
                print("Invalid Credencial......")
                return
            
        except sqlite3.Error as err:
            print(f"{err}")  

        data=[(Account_number,Name,Email,phone)]
        d=[]
        for data in data:
            d.append(data)

        print(d)
 
         
        try:
           
           if Account_number:
                self.cursor.executemany('insert into Deleted_Account(Account_number,Name,Email,Phone) values(?,?,?,?) ',(d))
                self.cursor.execute('delete from Account where Account_number=?',(Account_number,))
                self.conn.commit()
                print('Account has been deleted ')
           else:
               print("failed to delete the Account from the bank due to technical issue")
               return
                

        except sqlite3.Error as err:
            print(f"{err}")
    
           

    
    def Loan_Payment(self,Account_number,Payment):
        self.cursor.execute('select Amount,Pay_Amount,Rest_Amount from Account Loan where Account_number',(Account_number,))
        row=self.cursor.fetchone()

        if Account_number is None:
            print("There is no Loan On this Number")
            return
        
        if row[0]>0:
            Loan_paid=row[1]-Payment
            next_payment=row[2]-row[1]
            self.cursor.execute('insert into Loan(Account_number,Pay_Amount) values(?,?)',(Account_number,Payment))
            self.cursor.execute('insert into EMI_History (Account_number,Amount,Pay_Amount,Rest_Emi) values(?,?,?,?)',(Account_number,Amount,Loan_paid,next_payment))
            self.conn.commit()
        else:
            print("The Loan Amount Has Been Paid  Fully Good to server  ")


    def EMI_Calculate(self,Account_number,Amount,annual_rate,year):  
        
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

        self.cursor.execute('insert into Emi_Calculator(Account_number,Amount,Rate,Monthly_pay,Total_EMI,Tax_Amount,Final_Pay,Duration) values(?,?,?,?,?,?,?,?)',(Account_number,Amount,annual_rate,Pay_Amount,months,tax_amount,Final_amount,Duration))
        self.conn.commit()

        return Pay_Amount,annual_rate,Duration




    def EMI_Calculator(self,Amount,annual_rate,year):  
            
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
            
        
    
    def EMI_History(self,Account_number):
        self.cursor.execute('select Account_number from Loan where Account=? ',(Account_number,))
        hist=self.cursor.fetchall()

        if Account_number is None:
            print("Account Does not exixts in the Loan History table or there is no Loan History  of this Account ,loan has't been taken by this Account so")
            return
        

        view=self.cursor.fetchall(
            '''
            select Ac.Name,L.Account_number,.LH.Amount,LH.Pay_Amount,Em.Rate,LH.Date
            from Loan L 
            inner join Account as Ac
            inner join Loan_History as LH
            inner join EMI_Calculator as Em
            on L.Account_number=A.Account_number
            on A.Account_number=LH.Account_number
            on LH.Account_number=Em.Account
            '''
        )
        for views in view:
            print(f"Name of Customer :{view[0]}")
            print(f"Account number :{view[1]}")
            print(F"Amount :{view[2]}")
            print(f"Payment :{view[3]}")
            print(f"Rate :{view[4]}")
            print(f"Payment Date :{view[5]}")

    
    def get_custmer_loan(self,Account_number):
        Account_numbers=[]

        for account in Account_number:
            Account_numbers.append(account)
            
        return Account_numbers



    




            



bank=Bank(conn)


while True:
    try:
        print("\n1: Open Account " 
        "\n2: Deposit Amount " 
        "\n3:Withdraw Amount " 
        "\n4:Check Balance " 
        "\n5: Check History  "
        "\n6: View Details  " 
        "\n7: Loan  " 
        "\n8: Loan History " 
        "\n9: Transfer Amount " 
        "\n10: Loan History  " 
        "\n11: password Changed " 
        "\n12:Delete Account " 
        "\n13:Emi Calculator"
        "\n14:EMI History"
        "\n15: Exit")

        ch=int(input("Enter your Choice"))

        if ch==15:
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

        elif ch==7:
                import math

                print("======= LOAN TABLE =======")

                Account_number = int(input("Enter your Account Number: "))
                Amount = float(input("Enter Loan Amount: "))
                
                # Loan tenure
                year = int(input("Enter Loan Tenure (Years): "))
                 
                if year < 1:
                    print("Loan tenure must be at least 1 year.")
                    continue

                month=year*12


                while True:
                    try:
                        rate_5=5/100
                        rate_10=10/100
                        rate_15=15/100
                        rate_20=20/100                       

                        ## 5 tax 

                        monthly_rate_5 = rate_5 / 12

                                                
                        Pay_Amount_5 = (
                            Amount * monthly_rate_5 * (1 + monthly_rate_5) ** month
                        ) / (
                            (1 + monthly_rate_5) ** month - 1
                        )
                                                
                        final_amount = Pay_Amount_5 * month
                         
                        tax_amount_5= final_amount - Amount

                        ### 10 tax 
                        monthly_rate_10=rate_10/12
                                                
                        Pay_Amount_10 = (
                            Amount * monthly_rate_10 * (1 + monthly_rate_10) ** month
                        ) / (
                            (1 + monthly_rate_10) ** month - 1
                        )
                        final_amount_10=Pay_Amount_10*month
                        tax_amount_10=final_amount_10-Amount

                        ## 15 tax
                            
                        monthly_rate_15=rate_15/12
                                                
                        Pay_Amount_15 = (
                            Amount * monthly_rate_15 * (1 + monthly_rate_15) ** month
                        ) / (
                            (1 + monthly_rate_15) ** month - 1
                        )
                        final_amount_15=Pay_Amount_15*month
                        tax_amount_15=final_amount-Amount

                        ## 20  tax 
                        monthly_rate_20=rate_20/12 
                                                
                        Pay_Amount_20 = (
                            Amount * monthly_rate_20 * (1 + monthly_rate_20) ** month
                        ) / (
                            (1 + monthly_rate_20) ** month - 1
                        )
                        final_amount_20=Pay_Amount_20*month
                        tax_amount_20=final_amount-Amount



                        
                        print(f"""
                        1. 5% Interest Amount {round(Amount,2)}   Tax :{round(tax_amount_5,2)}  Final Pay:{round(final_amount,2)}    :Per Month EmI:{round(Pay_Amount_5,2)}
                        2. 10% Interest Amount {round(Amount,2)}  Tax :{round(tax_amount_10,2)} Final Pay:{round(final_amount_10,2)} :Per Month EmI:{round(Pay_Amount_10,2)}
                        3. 15% Interest Amount {round(Amount,2)}  Tax :{round(tax_amount_15,2)} Final Pay:{round(final_amount_15,2)} :Per Month EmI:{round(Pay_Amount_15,2)}
                        4. 20% Interest Amount {round(Amount,2)}  Tax :{round(tax_amount_20,2)} Final Pay:{round(final_amount_20,2)} :Per Month EmI:{round(Pay_Amount_20,2)}
                        5. Custom Interest Rate
                                """)

                        ch = int(input("Choose EMI Rate: "))

                        # Decide annual interest rate
                        if ch == 1:
                            annual_rate = 5

                        elif ch == 2:
                            annual_rate = 10

                        elif ch == 3:
                            annual_rate = 15

                        elif ch == 4:
                            annual_rate = 20

                        elif ch == 5:
                            annual_rate = float(input("Enter Custom Interest Rate (%): "))
  

                            if annual_rate < 5:
                                print("Interest rate must be at least 5%")
                                continue
  
                        else:
                            print("Invalid Choice.")
                            continue


                        
                        # Save EMI Details
                        bank.EMI_Calculate(
                            Account_number,
                            Amount,
                            annual_rate,
                            year
                            )
                        print("1. Yes \n2: No")
                        Auto_pay=int(input("Do you want to set Auto_pay"))
                        while True:
                            if Auto_pay==1:
                                bank.get_customer_loan(Account_number)
                            elif Auto_pay==2:
                                break

                        # Save Loan
                        bank.Loan_Apply(Account_number, Amount)

                        print("Loan Applied Successfully.")

                        break

                    except ValueError:
                        print("Please enter valid numeric values.")
        elif ch==8:
            print("======= LOAN History TABLE  =========  ")
            Account_number=int(input("Enter your Account number"))
            Pin=float(input("Enter Pin Account"))
            bank.Loan_History(Account_number,Pin)
             
        elif ch==9:
            print("=======  Transfer Amount Function =========  ")
            Account_number=int(input("Enter your Account number"))
            Pin=int(input("Enter Account pin"))
            bank.Transfer_Amount(Account_number,Pin)
            
        elif ch==10:
            print('======Loan Histort Function')
            Account_number=int(input('Enter your Account Number'))
            Pin=int(input('Enter your Pin Number'))
            bank.Loan_History(Account_number,Pin)

        elif ch==11:
            print('===password Changed Function')
            Account_number=int(input("Enter your Account number"))
            Phone=input("enter yout phone number")
            bank.password_changed(Account_number,Phone)
            

        elif  ch==12:
            print("====Delete Account Function====")

            Account_number=int(input("Enter your Account  number"))
             
            try:
                print("\n1:DO you Have Phone number right now \n2: Do you have Old Pin Number")
                while True:

                    ch=int("Enter your choice")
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
        bank.EMI_Calculator(Amount,annual_rate,year)
         

print("Connection has been Closed....... ")

# Save changes
conn.commit()
conn.close  


if  conn.close:
    print("Connection has been closed ")
    exit
else:
    print("Still Running .......")



        
 