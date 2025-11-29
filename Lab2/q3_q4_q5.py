import random
alphabet = []
for i in range(26):
    alphabet.append(chr(ord('a')+i))
print("Original alphabet: ",alphabet)
key = alphabet.copy()
random.shuffle(key)
print("Random generated key: ",key)

print()

print("The mapping of alphabet to key is:")
for i in range(26):
    print(f"{alphabet[i]} -> {key[i]}")

key_map = {}

for i in range(26):
    key_map[alphabet[i]] = key[i]

print()

print("The key map dictionary is:")
print(key_map)
text_str=''
cipher_text=''
with open('PES1UG23CS433.txt', 'r') as file:
    for i in file:
        text_str+=i.lower()

for i in text_str:
    if i in key_map.keys():
        # print(key_map[i], end='')
        cipher_text+=key_map[i]

    else:
        # print(i, end='')
        cipher_text+=i
print()
print("Ciphertext:")
print(cipher_text)

print()

print("The reverse key map dictionary is:")
reverse_key_map = {v: k for k, v in key_map.items()}
print(reverse_key_map)
plaintext=''
for i in cipher_text:
    if i in reverse_key_map.keys():
        # print(key_map[i], end='')
        plaintext+=reverse_key_map[i]
    else:
        # print(i, end='')
        plaintext+=i

print()
print("Plaintext:")
print(plaintext)