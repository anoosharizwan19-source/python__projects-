def get_number(number):
    while True:
        operand =(input("Number " + str(number) + ": "))
        try:
            return float(operand)
        except ValueError:
            print("Invalid input. Please enter a valid number.")

operand1 = get_number(1)
operand2 = get_number(2)
sign=input("Operator (+, -, *, /): ")

result=0
if sign == "+":
    result= operand1 + operand2
elif sign == "-":
    result= operand1 - operand2
elif sign == "*":
    result= operand1 * operand2
elif sign == "/":
    if operand2 != 0:
        result= operand1 / operand2
    else:
        print("Error: Division by zero is not allowed.")
        
print(result)