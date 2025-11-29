def compute_d2_cc1(i, max_k=16):
    """
    Compute D2 and CC1 values based on i for K = 1 to max_k.
    
    Args:
        i (int): the value obtained from step 1
        max_k (int): maximum value of K (default 16)
    Returns:
        dict: D2 and CC1 values
    """
    D2 = {}
    CC1 = {}

    for K in range(1, max_k + 1):
        d2_index = 16 - K       # D2[15], D2[14], ...
        D2[d2_index] = K ^ i
        CC1[d2_index] = D2[d2_index] ^ (K + 1)

        print(f"K = {K}")
        print(f"D2[{d2_index}] = 0x{D2[d2_index]:02X}")
        print(f"CC1[{d2_index}] = 0x{CC1[d2_index]:02X}")
        print("------")

    return D2, CC1

# Loop for K = 1 to 16
i = 0xCF  # Replace with your STEP 1 value
D2, CC1 = compute_d2_cc1(i, max_k=16)
