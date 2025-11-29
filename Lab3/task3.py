import secrets
import time
import platform

def generate_keys_dev(path, n=20, size=128):
    keys = []
    start = time.time()
    with open(path, 'rb') as f:
        for _ in range(n):
            keys.append(f.read(size))
    end = time.time()
    return keys, end - start

def generate_keys_secrets(n=20, size=128):
    keys = []
    start = time.time()
    for _ in range(n):
        keys.append(secrets.token_bytes(size))
    end = time.time()
    return keys, end - start

if __name__ == "__main__":
    print(f"Running on: {platform.system()} {platform.release()}")
    
    # Method 1: /dev/random
    print("\nGenerating keys from /dev/random")
    keys_random, t_random = generate_keys_dev("/dev/random")
    print(f"Time taken: {t_random:.4f} seconds for 20 keys")
    
    # Method 2: /dev/urandom
    print("\nGenerating keys from /dev/urandom")
    keys_urandom, t_urandom = generate_keys_dev("/dev/urandom")
    print(f"Time taken: {t_urandom:.4f} seconds for 20 keys")
    
    # Method 3: secrets
    print("\nGenerating keys using Python secrets module")
    keys_secrets, t_secrets = generate_keys_secrets()
    print(f"Time taken: {t_secrets:.4f} seconds for 20 keys")
    