text1 = input("Enter first text: ").replace(" ", "").lower()
text2 = input("Enter second text: ").replace(" ", "").lower()

if text1 == "" and text2 == "":
    print("Not anagrams")
elif sorted(text1) == sorted(text2):
    print("Anagrams")
else:
    print("Not anagrams")