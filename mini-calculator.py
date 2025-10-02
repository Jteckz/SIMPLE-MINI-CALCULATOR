def add(a, b):
    return a+b

def substraction(a, b):    
    return a-b

def multiplication(a, b):    
    return a*b

def division(a, b):    
    if b!=0:
        return a/b
    else:
        print('This is a mathematical error!')


print('___====Welcome to my Mini calculator====___')        
num1 = float(input('Enter the first digit: '))
num2 = float(input('Enter the second digit: '))
operation = input('Enter an operation(+,-,*,/): ')

if operation == '+':
    print('The sum is: ', add(num1, num2))    

elif operation == '-':    
    print('The substraction is: ', substraction(num1, num2))

elif operation == '*':
    print('The product is: ', multiplication(num1, num2))

elif operation == '/':    
    print('The answer is:', division(num1, num2))

else: 
       print('Invalid!')



