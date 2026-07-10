while True:
    print("=" * 30)
    print("Simple Calculator")
    print("=" * 30)

    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter valid numbers.")
        continue

    if operator == "+":
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
    elif operator == "-":
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
    elif operator == "*":
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
    elif operator == "/":
        if num2 != 0:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
        else:
            print("Error: Division by zero is not allowed.")
    else:
        print("Error: Invalid operator.")

    choice = input("Do you want to perform another calculation? (yes/no): ").strip().lower()   
    if choice == "yes":
        print("Starting a new calculation...")
        continue
    elif choice == "no":
        print("Exiting the calculator. Goodbye!")
        break
    else:
        print("Invalid option!")    