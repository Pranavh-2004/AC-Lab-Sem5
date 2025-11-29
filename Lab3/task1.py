import random
import time

def generate_time_seeded_key():
    # Seed with current time (in seconds, truncated to integer)
    seed_value = int(time.time())
    random.seed(seed_value)
    
    key_bytes = [random.randint(0, 255) for _ in range(16)]
    
    key_hex = ''.join(f'{byte:02x}' for byte in key_bytes)
    return key_hex, seed_value


if __name__ == "__main__":
    for i in range(3):  # Run quickly
        key, seed_used = generate_time_seeded_key()
        print(f"Run {i+1}: Key = {key} -- Current timestamp = {seed_used}")
        # time.sleep(1)  

# print("Keys generated with time delay")
print("Keys generated without time delay")
