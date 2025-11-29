import random

# alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
alphabet = []
for i in range(26):
    alphabet.append(chr(ord('a')+i))
print("Original alphabet: ",alphabet)
key = alphabet.copy()
random.shuffle(key)
print("Random generated key: ",key)

for i in range(26):
    print(f"{alphabet[i]} -> {key[i]}")