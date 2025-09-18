def divide_numbers(numerator, denominator):
    """
    Safely divide two numbers with error handling.

    Parameters:
        numerator (int or float): The number to be divided.
        denominator (int or float): The number to divide by.

    Returns:
        float: Result of the division if successful, else None.
    """
    try:
        result = numerator / denominator
        return result
    except ZeroDivisionError:
        print("❌ Error: Cannot divide by zero.")
    except TypeError:
        print("❌ Error: Both numerator and denominator must be numbers.")
    return None


print(divide_numbers(10, 2))     # ✅ Output: 5.0
print(divide_numbers(10, 0))     # ❌ Error: Cannot divide by zero.
