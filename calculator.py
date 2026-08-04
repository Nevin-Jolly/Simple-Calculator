num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Floor Division")
print("6. Modulus")
print("7. Exponentiation")

choice = int(input("Enter your choice: "))

if choice == 1:
    print(f"Addition: {num1 + num2}")
elif choice == 2:
    print(f"Subtraction: {num1 - num2}")
elif choice == 3:
    print(f"Multiplication: {num1 * num2}")
elif choice == 4:
    print(f"Division: {num1 / num2}")
elif choice == 5:
    print(f"Floor Division: {num1 // num2}")
elif choice == 6:
    print(f"Modulus: {num1 % num2}")
elif choice == 7:
    print(f"Exponentiation: {num1 ** num2}")
else:
    print("Invalid choice")
