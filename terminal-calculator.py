def collect(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def Distribution(a, b):
    return a / b

def multiply(a, b):
    return a * b

inp_num1 = float(input("please enter a number: "))
inp_process = input("which process do you want?: (+ , - , * , /) ")
inp_num2 = float(input("please enter a number: "))

if inp_process == "+":
    print(f"result = {collect(inp_num1, inp_num2)}")
elif inp_process == "-":
    print(f"result = {subtraction(inp_num1, inp_num2)}")
elif inp_process == "*":
    print(f"result = {multiply(inp_num1, inp_num2)}")
elif inp_process == "/":
    if inp_num2 != 0:
        print(f"result = {Distribution(inp_num1, inp_num2)}")
    else:
        print("Error: Division by zero!")
else:
    print("Invalid process selected!")