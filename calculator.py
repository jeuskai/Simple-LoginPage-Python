num1 = int(input("Enter number 1:"))
num2 = int(input("Enter number 2:"))
op=input("Choose operation : (+,-,*,/,%)")
if(op=='+'):
    print("The Addition is:",num1+num2)
elif(op=='-'):
    print("The Subtraction is:",num1-num2)
elif(op=='*'):
    print("The Multiplication is:",num1*num2)
elif(op=='/'):
    if(num2!=0):
        print("The Division is:",num1/num2)
    else:      
        print("Division by 0 is not possible")
elif(op=='%'):
    if(num2!=0):
         print("The Modulation is:",num1%num2)   
    else:
          print("Division by 0 is not possible")
else:
    print("Not Valid Operation")