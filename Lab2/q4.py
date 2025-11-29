import random
alphabet = []
for i in range(26):
    alphabet.append(chr(ord('a')+i))
print("Original alphabet: ",alphabet)
key = alphabet.copy()
random.shuffle(key)
print("Random generated key: ",key)

for i in range(26):
    print(f"{alphabet[i]} -> {key[i]}")

key_map = {}

for i in range(26):
    key_map[alphabet[i]] = key[i]

print(key_map)
text_str=''

with open('PES1UG23CS433.txt', 'r') as file:
    for i in file:
        text_str+=i.lower()

for i in text_str:
    if i in key_map.keys():
        print(key_map[i], end='')
    else:
        print(i, end='')