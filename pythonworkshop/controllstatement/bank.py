customer_balance=10000
customer_amount=int(input("Enter the customer_amount"))
if(customer_amount>customer_balance):
    print("insuffient balance")
else:
    print("Successfully amount debited")
    customer_balance-=customer_amount
    print(f"new customer_balance{customer_balance}")
