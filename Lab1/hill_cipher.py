def encrypt(plaintext, key):
    plaintext_matrix = [[ord(plaintext[0]) - ord("A"), ord(plaintext[1]) - ord("A")], [ord(plaintext[2]) - ord("A"), ord(plaintext[3]) - ord("A")]]
    ciphertext = ""
    ciphertext += chr((plaintext_matrix[0][0]*key[0][0] + plaintext_matrix[0][1]*key[1][0])%26 + ord("A"))
    ciphertext += chr((plaintext_matrix[0][0]*key[0][1] + plaintext_matrix[0][1]*key[1][1])%26 + ord("A"))
    ciphertext += chr((plaintext_matrix[1][0]*key[0][0] + plaintext_matrix[1][1]*key[1][0])%26 + ord("A"))
    ciphertext += chr((plaintext_matrix[1][0]*key[0][1] + plaintext_matrix[1][1]*key[1][1])%26 + ord("A"))
    return ciphertext

if __name__ == "__main__":
    plaintext = input("Enter plaintext: ")
    print("Enter key matrix: ")
    k1 = int(input("Row 0, Column 0: "))
    k2 = int(input("Row 0, Column 1: "))
    k3 = int(input("Row 1, Column 0: "))
    k4 = int(input("Row 1, Column 1: "))
    key = [[k1, k2],[k3, k4]]
    ciphertext = encrypt(plaintext, key)
    print("Ciphertext:", ciphertext)