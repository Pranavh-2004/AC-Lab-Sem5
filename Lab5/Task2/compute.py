def compute_d2_cc1(i, max_k):
    """
    Compute D2 and CC1 values based on i and K.
    
    Args:
        i (int): the value obtained from step 1
        max_k (int): the maximum value of K
    Returns:
        dict: D2 and CC1 values
    """
    D2 = {}
    CC1 = {}

    for K in range(1, max_k + 1):
        d2_index = 16 - K       # Example uses 15, 14, ...
        D2[d2_index] = K ^ i
        # Compute CC1 values
        CC1[d2_index] = D2[d2_index] ^ (K + 1)
        # If you need to compute previous CC1 values like CC1[15] repeatedly, handle here

        print(f"K = {K}")
        print(f"D2[{d2_index}] = 0x{D2[d2_index]:02X}")
        print(f"CC1[{d2_index}] = 0x{CC1[d2_index]:02X}")
        print("------")

    return D2, CC1

# Example usage:
i = 0xCF  # Replace with the value of i from STEP 1
max_k = 1
D2, CC1 = compute_d2_cc1(i, max_k)
