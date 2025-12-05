# Expression Solver

def expression_solver(a, b):
    return (a - b) + (a * b)

a_str = input("Enter value for a: ")
b_str = input("Enter value for b: ")
a = int(a_str)
b = int(b_str)

result = expression_solver(a, b)
print("The result of (a - b) + (a * b) is " + str(result))
