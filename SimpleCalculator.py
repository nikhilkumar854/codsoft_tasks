print("===== Simple Calculator =====")
# taking input from user
num1 = float(input("enter first number: "))
num2 = float(input("enter second number: "))

print("\nchoose operator:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("enter your choice (1/2/3/4): ")

if choice =='1':
    print("result =",num1+num2)
elif choice =='2':
    print("result =",num1-num2)
elif choice =='3':
    print("result =",num1*num2)
elif choice =='4':
    if num2!=0:
       print("result =",num1/num2)
    else:
        print("error: division by 0 is not defined")
else :
    print("invalid choice, please select 1,2,3,4. ")           
               
