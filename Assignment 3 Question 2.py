def calculate_average(*args):
    """
    Calculate the average of a variable number of numeric arguments.
    
    Parameters:
        *args (float or int): A variable number of numbers to average.
    
    Returns:
        float: The average of the provided numbers.
    
    Raises:
        ValueError: If no arguments are provided.
    
    Example:
        >>> calculate_average(10, 20, 30)
        20.0
        >>> calculate_average(5)
        5.0
    """
    if not args:
        raise ValueError("At least one number must be provided to calculate the average.")
    
    return sum(args) / len(args)

print(calculate_average(10, 20, 30))

