# Define variables
temperature = 25
is_raining = False

# Compare temperature with a threshold
if temperature > 30:
    print("It's hot outside!")
elif temperature > 20:
    print("It's warm ", end="")
    print("outside.")
else:
    print("It's cold outside.")

# Check the raining state and adjust the message
if is_raining:
    print("Remember to bring an umbrella.")
else:
    print("Enjoy the sunny weather!")
