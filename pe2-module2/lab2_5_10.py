word = input("Enter your word you wish to find: ").upper()
strn = input("Enter string you wish to search through the word: ").upper()

found_word = True 
start = 0 

for char in word:
    pos = strn.find(char, start) 
    if pos < 0: 
        found = False
        break
    start = pos + 1  
if found_word:
    print("Yes")
else:
    print("No")
