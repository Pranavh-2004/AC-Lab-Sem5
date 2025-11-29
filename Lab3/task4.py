import math
from collections import Counter
import secrets

def calculate_entropy(data: bytes) -> float:
    # Calculate Shannon entropy in bits per byte
    if not data:
        return 0.0
    
    length = len(data)
    counts = Counter(data)
    
    entropy = 0.0
    for count in counts.values():
        p_x = count / length
        entropy -= p_x * math.log2(p_x)
    return entropy

if __name__ == "__main__":
    # Collect 100000 bytes from each source
    test_data = {
        'dev_random': open('/dev/random', 'rb').read(100000),
        'dev_urandom': open('/dev/urandom', 'rb').read(100000),      
        'secrets': secrets.token_bytes(100000),
        'pattern': bytes(range(64)) * (100000 // 64) + bytes(range(100000 % 64)),
        'zeros': b'\x00' * 100000  
    }

    print("Entropy results (bits/byte):\n")
    for name, data in test_data.items():
        H = calculate_entropy(data)
        print(f"{name:10s} → {H:.4f} bits/byte")