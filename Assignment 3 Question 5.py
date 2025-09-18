# Sample list of temperatures in Celsius
celsius_temps = [0, 10, 20, 30, 40]

# Convert to Fahrenheit using lambda + map
fahrenheit_temps = list(map(lambda c: c * 9/5 + 32, celsius_temps))

# Print results
print("Celsius temperatures:", celsius_temps)
print("Fahrenheit temperatures:", fahrenheit_temps)
