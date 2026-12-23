def sum(a,b):
 return (a+b)
def subtract(a,b):
 return(a-b)
def multiply(a,b):
 return(a*b)
def divide(a,b):
 return(a/b)
print("Simple basic calculations:")
print("Addition")
print("Subtraction")
print("Multiplication")
print("Division")
reply=str(input("Which calculation do you want to perform?"))
try:
 a=int(input("Enter the value of a:"))
 b=int(input("Enter the value of b:"))
 if reply=="Addition":
  result=sum(a,b)
  print(f"The addition of two numbers is:{result}")
 elif reply=="Subtraction":
  result=subtract(a,b)
  print(f"The subtraction of two numbers is:{result}")
 elif reply=="Multiplication":
  result=multiply(a,b)
  print(f"The multiplication of two numbers is:{result}")
 elif reply=="Division":
  result=divide(a,b)
  print(f"The division of two numbers is:{result}")
 else:
    print("Your reply is invalid.")
except ValueError:
 print("Invalid input\n Please enter whole numbers")  
except ZeroDivisionError:
 print("Division by 0 is undefined ")
 