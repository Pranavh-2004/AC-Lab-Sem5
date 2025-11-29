ciphertext=''
with open('Lab2/q7_input.txt', 'r') as file:
    for i in file:
        ciphertext+=i
print(ciphertext)

alphabet = []
for i in range(26):
    alphabet.append(chr(ord('A')+i))
print(alphabet)

char_freq = {}
for i in alphabet:
    char_freq[i] = ciphertext.count(i)
print(char_freq)

print("Letter frequency analysis:")
for i in char_freq:
    print(f"{i}:{char_freq[i]}")

standard_english_frequency = ['E', 'T', 'A', 'O', 'I', 'N', 'S', 'H', 'R', 'D', 'L', 'U', 'C', 'M', 'W', 'F', 'G', 'Y', 'P', 'B', 'V', 'K', 'J', 'X', 'Q', 'Z']

print("Sorted reverse frequency:")
sorted_letters = sorted(char_freq, key=char_freq.get, reverse=True)
for letter in sorted_letters:
    print(f"{letter}: {char_freq[letter]}")

char_freq_reversed = []
for i in sorted_letters:
    char_freq_reversed.append(i)

print(char_freq_reversed)

approx_plaintext=''

mapping_dict = {}

for i in range(26):
    mapping_dict[char_freq_reversed[i]] = standard_english_frequency[i]

print(mapping_dict)

print()
    
for i in ciphertext:
    if i in char_freq_reversed:
        print(mapping_dict[i], end='')
    else:
        print(i, end='')