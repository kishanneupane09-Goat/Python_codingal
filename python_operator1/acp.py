#Ask the user to enter a number and convert it to a float (to allow decimals)
number = float(input("Enter a number to find its square root: "))

# Calculate the square root using the ** operator
square_root = number ** 0.5

# Print the result
print("The square root of", number, "is", square_root)