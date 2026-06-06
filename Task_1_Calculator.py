while True:
    print("===== Simple Calculator =====")
    print("Select an operation:")
    print("1. Addition       (+)")
    print("2. Subtraction    (-)")
    print("3. Multiplication (*)")
    print("4. Division       (/)")  
    print("=============================")

    # Take the user's operation choice
    choice = input("Enter choice (1/2/3/4): ")

    # Take two numbers as input from the user
    num1 = float(input("Enter first number : "))
    num2 = float(input("Enter second number: "))

    # Perform the selected operation using if-elif-else
    if choice == "1":
        result = num1 + num2
        print(f"\nResult: {num1} + {num2} = {result}")

    elif choice == "2":
        result = num1 - num2
        print(f"\nResult: {num1} - {num2} = {result}")

    elif choice == "3":
        result = num1 * num2
        print(f"\nResult: {num1} * {num2} = {result}")

    elif choice == "4":
        # Check for division by zero before dividing
        if num2 == 0:
            print("\nError: Division by zero is not allowed!")
        else:
            result = num1 / num2
            print(f"\nResult: {num1} / {num2} = {result}")

    else:
        # Handle invalid menu choice
        print("\nInvalid choice! Please select 1, 2, 3, or 4.")

    again = input("\nPress Enter to perform another calculation, or type q to quit: ")
    if again.lower() == "q":
        print("Goodbye!")
        break
    print()
