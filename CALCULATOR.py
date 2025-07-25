                                # Simple Python Calculator 🧮

print("=== Welcome to the Python Calculator created by  Anmol Trivedi ===")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))


print("\nSelect operation:")
print("  +  for Addition")
print("  -  for Subtraction")
print("  *  for Multiplication")
print("  /  for Division")

op = input("Enter your choice (+, -, *, /): ")


if op == '+':
    print(f"Result: {a} + {b} = {a + b}")
elif op == '-':
    print(f"Result: {a} - {b} = {a - b}")
elif op == '*':
    print(f"Result: {a} * {b} = {a * b}")
elif op == '/':
    if b != 0:
        print(f"Result: {a} / {b} = {a / b}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation.")

print("=== Calculation Complete ===")
