from collections import Counter


def are_anagrams(str1: str, str2: str) -> bool:
    # 1. Use a generator expression to clean and filter in one go
    # This is memory efficient and very "Pythonic"
    clean1 = [char.lower() for char in str1 if char.isalnum()]
    clean2 = [char.lower() for char in str2 if char.isalnum()]

    # 2. Short-circuit: if they are empty or different lengths, they can't be anagrams
    if not clean1 or len(clean1) != len(clean2):
        return False

    # 3. The Pro Move: Use Counter for O(n) efficiency
    # It counts the frequency of each character and compares the dictionaries
    return Counter(clean1) == Counter(clean2)


# Execution block
if __name__ == "__main__":
    # Get input and strip whitespace immediately
    t1, t2 = input("Text 1: "), input("Text 2: ")

    # Modern f-string output with a ternary operator
    result = "Anagrams!" if are_anagrams(t1, t2) else "Not anagrams."
    print(f"Result: {result}")
