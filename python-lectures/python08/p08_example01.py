def get_unique_numbers():
    my_list = []
    num_count = 0

    # Loop to get 5 numbers from the user
    while num_count < 5:
        user_input = input(f"Enter number {num_count + 1}: ")
        try:
            number = int(user_input)
            my_list.append(number)
            num_count += 1  # Increment count only if input is a valid number
        except ValueError:
            print("Invalid input. Please enter an integer.")

    # Create a new list to store unique numbers
    unique_list = []
    # Iterate through the original list
    for num in my_list:
        # If the number is not already in the unique_list, add it
        if num not in unique_list:
            unique_list.append(num)

    print("My result list")
    print(unique_list)


# Call the function to get unique numbers
get_unique_numbers()
