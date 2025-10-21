expr = input("Enter your math expression: ")

try:
    result = eval(expr)
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Division by zero")
except:
    print("Invalid expression")
