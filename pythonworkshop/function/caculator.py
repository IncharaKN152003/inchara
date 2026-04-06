def userInput():
    first_input=int(input("Enter the first number:"))
    second_input=int(input("Enter the second number:"))
    return first_input,second_input

def add(a=0,b=0):
    return a+b
def sub(a=0,b=0):
    return a-b
def mult(a=0,b=0):
    return a*b
def div(a=0,b=0):
    return a/b
print("Welcome to calculation!!!")
while True:
    print("Select the choose:\n 1:Add \n 2:Sub \n 3:Mult \n 4:Div \n 5:stop ")
    choose_num=int(input("Enter the choose:"))

    if (choose_num==1):
      x,y= userInput()
      print(f"Addition of two number:{add(x,y)}")
      add(x,y)
    elif( choose_num ==2 ):
      x, y = userInput()
      print(f"Substraction of two number:{sub(x, y)}")
      sub(x, y)
    elif (choose_num ==3 ):
      x, y = userInput()
      print(f"Multiplication of two number:{mult(x, y)}")
      mult(x, y)
    elif (choose_num == 4):
        x, y = userInput()
        print(f"Division of two number:{div(x, y)}")
        div(x, y)

    elif( choose_num == 5):
        print("Thank you for calculating")
        break






