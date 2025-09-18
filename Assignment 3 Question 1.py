def classify_number(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"


# Loop until a valid integer is entered
while True:
    user_input = input("Enter an integer: ")
    try:
        number = int(user_input)   
        result = classify_number(number)
        print(f"The number {number} is {result}.")
        break   # exit loop if conversion succeeds
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
