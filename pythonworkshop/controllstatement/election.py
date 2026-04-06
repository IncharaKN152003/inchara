Age=int(input("Enter your age:"))
def vote(Age):
    if(Age>18):
        print("eligible to vote")
    elif(Age<18):
        print("Not eligible")

        vote(Age)

