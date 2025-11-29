#!/usr/bin/env python3
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

cipher_hex = "d06bf9d0dab8e8ef880660d2af65aa82"
iv_hex     = "09080706050403020100A2B2C2D2E2F2"
expected_msg = bytes.fromhex("255044462d312e350a25d0d4c5d80a34")
print(len(bytes.fromhex(cipher_hex)))  
print(len(bytes.fromhex(iv_hex)))      

cipher_bytes = bytes.fromhex(cipher_hex)
iv_bytes     = bytes.fromhex(iv_hex)

with open("keys.txt") as f:
    for line_num, line in enumerate(f, 1):
        key_hex = line.strip()
        if not key_hex:
            continue
        key = bytes.fromhex(key_hex)
        try:
            cipher = AES.new(key, AES.MODE_CBC, iv_bytes)
            # remove unpad if ciphertext is exactly 16 bytes with no PKCS#7
            decrypted = cipher.decrypt(cipher_bytes)
            if decrypted == expected_msg:
                print(f"[+] Key found on line {line_num}: {key_hex}")
                print(f"Decrypted plaintext (hex): {decrypted.hex()}")
                break
        except Exception:
            continue
    else:
        print("[-] No matching key found.")