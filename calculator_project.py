num1=float(input("Enter the  first number:"))
operator=input("Enter the operator(+,*,-,%,//,**):")
num2=float(input("Enter the  second number :"))

if operator=='*':
    multiplication=num1*num2
    print(multiplication)

elif operator=='+':
    sum=num1+num1
    print(sum)
        
elif operator=='//':
    floor_Division=num1//num2
    print(floor_Division)
elif operator=='%':
    modulus=num1%num2
    print(modulus)
elif operator=='-':
    subtraction=num1-num2
    print(subtraction)
elif operator=='**':
    power=num1**num2
    print(power)
elif operator=='/':
    if num2==0:
        print("Error! Division By Zero is not allowed")
    else:
      Division=num1/num2
      print(Division)
else:
    print("Invalid Operator Entered!")

