# Simple Calculator

print("🧮 Simple Calculator")
print("Choose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

# Taking inputs
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
choice = input("Enter operation (+, -, *, /): ")

# Performing calculation
if choice == "+":
    result = num1 + num2
    print(f"✅ Result: {num1} + {num2} = {result}")

elif choice == "-":
    result = num1 - num2
    print(f"✅ Result: {num1} - {num2} = {result}")

elif choice == "*":
    result = num1 * num2
    print(f"✅ Result: {num1} * {num2} = {result}")

elif choice == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"✅ Result: {num1} / {num2} = {result}")
    else:
        print("❌ Error: Division by zero is not allowed!")

else:
    print("⚠️ Invalid operation choice. Please use +, -, * or /.")
