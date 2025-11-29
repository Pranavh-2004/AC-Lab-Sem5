#!/usr/bin/env python3
# decrypt_try_both.py
# Tries two PRNG reproductions for a given seed range:
#  - Python's random.Random(seed).randint(0,255)
#  - C library srand(seed); rand() % 256 (via ctypes)
#
# For each generated 16-byte key, do AES-128-CBC decrypt and compare
# decrypted bytes (raw) to expected plaintext bytes (from hex).

import sys
import time
import random
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import ctypes

# === CONFIGURE THESE ===
cipher_hex   = "d06bf9d0dab8e8ef880660d2af65aa82"
iv_hex       = "09080706050403020100A2B2C2D2E2F2"
expected_plaintext_hex = "255044462d312e350a25d0d4c5d80a34"

# epoch window (inclusive)
# You can also compute these using datetime -> int or from the date command.
# For your task:
value1 = 1523979529  # 2018-04-17 21:08:49
value2 = 1523986729  # 2018-04-17 23:08:49
# ========================

cipher_bytes = bytes.fromhex(cipher_hex)
iv_bytes     = bytes.fromhex(iv_hex)
expected_msg = bytes.fromhex(expected_plaintext_hex)

# sanity checks
if len(iv_bytes) != 16:
    print("IV is not 16 bytes!", len(iv_bytes))
    sys.exit(1)
if len(cipher_bytes) % 16 != 0:
    print("ciphertext length not a multiple of AES block size:", len(cipher_bytes))
    # continue anyway if last block exists

# prepare C libc srand/rand binding
# Try common libc names; CDLL(None) sometimes works too.
libc = None
for libname in ("libc.dylib", "libc.so.6", None):
    try:
        libc = ctypes.CDLL(libname) if libname else ctypes.CDLL(None)
        # declare signatures
        libc.srand.argtypes = (ctypes.c_uint,)
        libc.srand.restype = None
        libc.rand.argtypes = ()
        libc.rand.restype = ctypes.c_int
        break
    except Exception:
        libc = None

if libc is None:
    print("Warning: could not bind libc srand/rand. C-PRNG test will be skipped.")
else:
    print("Using libc:", libc._name)

def key_from_python_seed(seed):
    r = random.Random(seed)
    kb = bytes(r.randint(0,255) for _ in range(16))
    return kb

def key_from_c_seed(seed):
    # Uses libc.srand/srand and libc.rand; this affects libc's RNG state in this process.
    libc.srand(ctypes.c_uint(seed))
    arr = []
    for _ in range(16):
        v = libc.rand()
        arr.append(v % 256)
    return bytes(arr)

def try_decrypt_with_key(key_bytes):
    # AES-128-CBC with given key and IV
    try:
        cipher = AES.new(key_bytes, AES.MODE_CBC, iv_bytes)
        plain = cipher.decrypt(cipher_bytes)
        # We compare raw bytes. If PKCS#7 padding was used in encryption,
        # you may want to unpad before comparing.
        # If you expect padding, use unpad(plain, AES.block_size)
        return plain
    except Exception as e:
        return None

start = time.time()
checked = 0
found = False

for seed in range(value1, value2 + 1):
    # try python PRNG
    key_py = key_from_python_seed(seed)
    plain_py = try_decrypt_with_key(key_py)
    checked += 1
    if plain_py == expected_msg:
        print("[+] FOUND using Python PRNG!")
        print("seed:", seed)
        print("key (hex):", key_py.hex())
        print("plaintext (hex):", plain_py.hex())
        found = True
        break

    # try C PRNG (only if libc bound)
    if libc is not None:
        key_c = key_from_c_seed(seed)
        plain_c = try_decrypt_with_key(key_c)
        if plain_c == expected_msg:
            print("[+] FOUND using C libc rand() PRNG!")
            print("seed:", seed)
            print("key (hex):", key_c.hex())
            print("plaintext (hex):", plain_c.hex())
            found = True
            break

    # progress display
    if checked % 500 == 0:
        elapsed = time.time() - start
        rate = checked / elapsed if elapsed > 0 else 0
        print(f"checked {checked} seeds ({seed}), rate {rate:.1f}/s")

if not found:
    print("[-] No match found in the given range for either PRNG.")
else:
    print("[*] Done.")