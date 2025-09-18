while True:
    try:
        # Ask user for input
        user_input = input("Enter a number: ")
        
        # Try converting input to an integer
        number = int(user_input)
        
        # If successful, print result and break loop
        print(f"Thank you! You entered the number {number}.")
        break
    
    except ValueError:
        # Handle invalid input
        print("❌ Invalid input. Please enter a valid integer.")
