#A-Z 65-90 a-z 97-122

def CeaserCipher(sentence):
 c_char = list()
 for char in sentence:
        if char.isalpha():
           if char.isupper():
               temp_c = ord(char)+2
               if temp_c > ord('Z'):
                   temp_c -= 26
                   c_char.append(chr(temp_c))
               else:
                   c_char.append(chr(temp_c))
           else:
            temp_c = ord(char) + 2
            if temp_c > ord('z'):
                   temp_c -= 26
                   c_char.append(chr(temp_c))
            else:
                   c_char.append(chr(temp_c))
        else:
            c_char.append(char)
 for char_convert in c_char:
    print(char_convert)


 text = input('Enter a message:')
 CeaserCipher(text)