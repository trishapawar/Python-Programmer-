num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

choice = input("Operation (+, -, *, /): ")

if choice == "+":
    print("Answer =", num1 + num2)

elif choice == "-":
    print("Answer =", num1 - num2)

elif choice == "*":
    print("Answer =", num1 * num2)

elif choice == "/":
    print("Answer =", num1 / num2)

else:
    print("Invalid Operation")
