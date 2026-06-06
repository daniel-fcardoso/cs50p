exp = input("Expression: ")
x, op, y = exp.split()
x = float(x)
y = float(y)
match op:
    case "+":
        print(x + y)
    case "-":
        print(x - y)
    case "*":
        print(x * y)
    case "/":
        print(x / y)
