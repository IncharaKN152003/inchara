balance=10000
type=input("Enter the type credit/debit:")
if(type=="credit"):
    credit_amount=int(input("Enter the credit_amount"))
    balance=balance+credit_amount;
    print(f"new customer balance{balance}")
elif(type=="debit"):
    debit_amount=int(input("Enter the debit_amount:"))
if(balance>debit_amount):
    balance = balance-debit_amount
    print(f"amount debited and the curent balance:{balance}")
else:
    print("insuffient balance")








