def calculator():
    print("\n advanced calculator")
    print("type 'exit' anytime to quit")
    while True:
        num1 = input("Enter first number: ")
        if num1.lower() == 'exit':
            print("Exiting calculator. Goodbye!")
            break
        num2 = input("Enter second number: ")
        if num2.lower() == 'exit':
            print("Exiting calculator. Goodbye!")
            break
        operator = input("Enter operator (+, -, *, /): ")
        if operator.lower() == 'exit':
            print("Exiting calculator. Goodbye!")
            break

        try:
            num1 = float(num1)
            num2 = float(num2)
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 != 0:
                    result = num1 / num2
                else:
                    print("Error: Division by zero is not allowed.")
                    continue
            else:
                print("Invalid operator. Please use +, -, *, or /.")
                continue

            print(f"Result: {result}")
        except ValueError:
            print("Invalid input. Please enter numeric values for numbers.")
calculator() 