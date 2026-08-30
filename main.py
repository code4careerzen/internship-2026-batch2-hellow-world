num1=int(input("enter number 1:"))
num2=int(input("enter number 2:"))
operator=input("enter your operation(+,-,*,/):")
if(operator=="+"):
    print("addition=",num1+num2)
elif(operator=="-"):
    print("substraction=",num1-num2)
elif(operator=="*"):
    print("multiplication=",num1*num2)
elif(operator=="/"):
    print("division=",num1/num2)
else:
    print("Invalid operation")