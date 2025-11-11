# Open a new file, functional_calculator.py.


import sys

# Create separate functions for add, subtract, multiply, and divide.

# For Addition
def add(a,b):       
    return (a+b)
# For substraction
def sub(a,b):
    print(a-b)
# For multiplication
def multiply(a,b):
    print(a*b)
# For Division
def divide(a,b):
    print(a/b)
# creat a main function chech svs.argv
def main():
    if len(sys.argv)!=4:
        print("Error")
        return
    # Your script should expect 3 arguments: num1, operation, num2.

try:
        num1=float(sys.argv[1])
        operation=(sys.argv[2])
        num2=float(sys.argv[3])
except ValueError:
        print("Error ! Plz Enter Valid number")

        # Python Functinal calculator

if operation == '+':
        result = add(num1, num2)

elif operation =='-':
     result=sub(num1,num2)
elif operation == '*':
     result=multiply(num1,num2)
elif operation =='/':
     result=divide(num1,num2)

else:
    result =("Enter Correct Value")            
    # print the result 
     
print("Result is",result)     