#!/usr/bin/python3
import socket
from binascii import hexlify, unhexlify

# XOR two bytearrays
def xor(first, second):
    return bytearray(x ^ y for x, y in zip(first, second))

class PaddingOracle:

    def __init__(self, host, port) -> None:
        self.s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.s.connect((host, port))

        ciphertext = self.s.recv(4096).decode().strip()
        self.ctext = unhexlify(ciphertext)

    def decrypt(self, ctext: bytes) -> str:
        self._send(hexlify(ctext))
        return self._recv()

    def _recv(self):
        resp = self.s.recv(4096).decode().strip()
        return resp

    def _send(self, hexstr: bytes):
        self.s.send(hexstr + b'\n')

    def __del__(self):
        try:
            self.s.close()
        except:
            pass


def p2_display(C1: bytearray, D2: bytearray, discovered: list) -> str:
    """
    Return a human-friendly P2 display where discovered bytes are shown
    as two-hex-digit values and undiscovered bytes are shown as '00'.
    """
    parts = []
    for i in range(16):
        if discovered[i]:
            parts.append(f"{(C1[i] ^ D2[i]):02x}")
        else:
            parts.append("00")
    return "".join(parts)


if __name__ == "__main__":
    oracle = PaddingOracle('10.9.0.80', 5000)

    # Get the IV + Ciphertext from the oracle
    iv_and_ctext = bytearray(oracle.ctext)
    IV    = iv_and_ctext[0:16]
    C1    = iv_and_ctext[16:32]  # 1st block of ciphertext
    C2    = iv_and_ctext[32:48]  # 2nd block of ciphertext
    print("Initial blocks:")
    print("IV:  " + IV.hex())
    print("C1:  " + C1.hex())
    print("C2:  " + C2.hex())
    print()

    ###############################################################
    # Initialize D2 (display-friendly). We'll replace entries as we find them.
    D2 = bytearray(16)
    # initialize with C1 to make intermediate XOR output look neat (optional)
    for idx in range(16):
        D2[idx] = C1[idx]

    # track which bytes of D2 have been discovered
    discovered = [False] * 16

    # CC1 is the block we will modify and send along with C2
    CC1 = bytearray(16)
    for idx in range(16):
        CC1[idx] = 0x00

    ###############################################################
    # Perform automated padding-oracle attack for bytes K = 1..16
    # We discover D2 bytes from last (index 15) to first (index 0).
    for K in range(1, 17):
        pad_val = K
        byte_index = 16 - K

        # prepare CC1 for the current padding value:
        # for already discovered bytes j > byte_index set CC1[j] = D2[j] ^ pad_val
        for j in range(15, byte_index, -1):
            CC1[j] = D2[j] ^ pad_val

        # brute-force current byte
        found = False
        for i in range(256):
            CC1[byte_index] = i
            # send IV || CC1 || C2 and check response
            status = oracle.decrypt(IV + CC1 + C2)
            if status == "Valid":
                print(f"--- Iteration K={K} (byte index {byte_index}) ---")
                print("Valid: i = 0x{:02x}".format(i))
                print("CC1: " + CC1.hex())
                # compute D2[byte_index] = i ^ pad_val
                D2[byte_index] = i ^ pad_val
                discovered[byte_index] = True
                found = True

                # Print current C1, C2, and P2 (with 00 for unknown bytes)
                print("C1:  " + C1.hex())
                print("C2:  " + C2.hex())
                print("P2:  " + p2_display(C1, D2, discovered))
                print()
                break

        if not found:
            raise RuntimeError("No valid byte found for K={} (index {})".format(K, byte_index))

    ###############################################################
    # Once you get all the 16 bytes of D2, you can easily get P2
    P2 = xor(C1, D2)
    print("Final result:")
    print("C1:  " + C1.hex())
    print("C2:  " + C2.hex())
    print("P2:  " + P2.hex())
