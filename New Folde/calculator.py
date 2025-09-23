num =float(input("Enter first number :"))
num1 =float (input("Enter second number number :"))
print("Operations:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Enter your choice 1, 2, 3, 4 ")
if choice =='1':
    print("Result =", num+num1)
elif choice =='2':
    print("Result =", num-num1)
elif choice =='3':
    print("Result =", num*num1)
elif choice =='4':
    if num1 !=0:
        print("Result =", num/num1)
    else:
         print("Error! Division by zero not allowed.")
else:
    print("Invalid choice please select 1, 2, 3, 4")
