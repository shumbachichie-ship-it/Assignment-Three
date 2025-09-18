import random

def generate_random_numbers(count=10, start=1, end=100):
    """Generate a list of random integers between start and end."""
    return [random.randint(start, end) for _ in range(count)]

def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    return sum(numbers) / len(numbers) if numbers else 0

# Generate 10 random integers
random_numbers = generate_random_numbers()

# Calculate average
average = calculate_average(random_numbers)

# Print results
print("Generated numbers:", random_numbers)
print("Average:", average)
