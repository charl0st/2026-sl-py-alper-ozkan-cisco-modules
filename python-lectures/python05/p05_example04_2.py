def are_anagrams(str1, str2):
    # 1. Clean the first string: remove spaces/symbols and convert to lowercase
    clean1 = ""
    for char in str1:
        if char.isalnum(): # Check if the character is a letter or a number
            clean1 = clean1 + char.lower()

    # 2. Clean the second string exactly the same way
    clean2 = ""
    for char in str2:
        if char.isalnum():
            clean2 = clean2 + char.lower()

    # 3. Check if the cleaned strings are empty
    if clean1 == "" or clean2 == "":
        return False

    # 4. Check if they have the same length
    # If they don't, they cannot be anagrams
    if len(clean1) != len(clean2):
        return False

    # 5. MAIN LOGIC: Sort both strings and compare them
    # If they are anagrams, they must have the exact same letters when sorted
    if sorted(clean1) == sorted(clean2):
        return True
    else:
        return False

# Get input from the user
text1 = input("Enter the first text: ")
text2 = input("Enter the second text: ")

# Check and print the result
if are_anagrams(text1, text2):
    print("These are anagrams!")
else:
    print("These are NOT anagrams.")