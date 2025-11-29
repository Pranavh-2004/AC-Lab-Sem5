def encrypt(text, shift):
    res = ""
    for i in range(len(text)):
        if(text[i].isupper()):
            res+=chr(((ord(text[i]))-ord('A')+shift)%26 + ord('A'))
        elif(text[i].islower()):
            res+=chr(((ord(text[i]))-ord('a')+shift)%26 + ord('a'))
        else:
            continue
    return res

def decrypt(ciphertext, shift):
    res = ""
    for i in range(len(ciphertext)):
        if(text[i].isupper()):
            res+=chr((ord(ciphertext[i])-ord('A')-shift)%26 + ord('A'))
        elif(text[i].islower()):
            res+=chr(((ord(ciphertext[i]))-ord('a')-shift)%26 + ord('a'))
        else:
            continue
    return res

if __name__ == "__main__":
    text = input("Enter the text to encrypt: ")
    shift = int(input("Enter the shift value: "))
    ciphertext = encrypt(text, shift)
    print("Encrypted text: ",ciphertext)
    plaintext = decrypt(ciphertext, shift)
    print("Decrypted text: ",plaintext)