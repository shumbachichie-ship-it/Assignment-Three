# List of names
names = ["Chido", "Tadiwa", "Anisha", "Faith", "Keith"]

# Write names to file (each on a new line)
with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

print("✅ Names written to names.txt")

# Read names back from file and print them
with open("names.txt", "r") as file:
    print("📖 Reading names from file:")
    for line in file:
        print(line.strip())  
