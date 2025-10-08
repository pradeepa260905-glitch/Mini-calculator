
def mini_calculator_one_menu():
    
    print("--- Mini Calculator ---")
 
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    while True:
        choice = input("Enter your choice: ")

        if choice == '5':
            print("Exiting calculator... Goodbye!")
            break

        if choice in ('1', '2', '3', '4'):
            try:
                
                num1_str = input("Enter first number: ")
                num2_str = input("Enter second number: ")

                num1 = float(num1_str)
                num2 = float(num2_str)
                
                result = None

                if choice == '1':
                    result = num1 + num2
                elif choice == '2':
                    result = num1 - num2
                elif choice == '3':
                    result = num1 * num2
                elif choice == '4':
                    
                    if num2 == 0:
                        print("Error: Division by zero is not allowed.")
                        continue
                    result = num1 / num2

               
                if result == int(result) and choice != '4':
                    print(f"Result = {int(result)}")
                else:
                    print(f"Result = {result}")

            except ValueError:
                print("Invalid input! Please enter valid numbers for the operation.")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    mini_calculator_one_menu()