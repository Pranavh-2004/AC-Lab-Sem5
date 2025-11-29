# UE23CS342AA4 : Applied Cryptography Laboratory

This repository contains code, documentation, and detailed problem statements for the laboratory exercises conducted during the fifth semester as part of the **Applied Cryptography (AC)** course.

## Repository Overview

The repository is structured into weekly lab folders, a CTF challenge collection, and additional materials including case studies and optional assignments.

### Folders

- **Lab1**: Classical Ciphers - Implementation of fundamental encryption techniques including Caesar cipher, Hill cipher, and Playfair cipher.
- **Lab2**: Cryptanalysis and Frequency Analysis - Breaking classical ciphers using statistical methods and frequency analysis techniques.
- **Lab3**: Random Number Generation and Stream Ciphers - Implementation and analysis of pseudo-random number generators and stream cipher operations.
- **Lab4**: Block Ciphers and DES - Understanding symmetric key cryptography with hands-on implementation of encryption/decryption algorithms in C.
- **Lab5**: Padding Oracle Attack - Exploiting CBC mode vulnerabilities and understanding padding schemes through automated attack implementations.
- **Lab6**: RSA Cryptosystem - Public key cryptography implementation covering key generation, digital signatures, encryption, and decryption using OpenSSL.
- **Lab7**: TLS/SSL and PKI - Transport Layer Security implementation with certificate authorities, HTTPS proxy setup, and secure communication protocols.
- **AC_CTF**: Applied Cryptography Capture The Flag challenges covering various cryptographic techniques including:
  - Classical ciphers (Caesar, Vigenère, Playfair)
  - Steganography and encoding schemes
  - Modern cipher analysis
  - Certificate and TLS vulnerabilities
- **Case_Study**: Analysis of real-world cryptographic incidents, including the Colonial Pipeline ransomware attack.
- **Optional_Assignment**: Additional cryptographic challenges and extended learning materials.

## About the Course

The course, _UE23CS342AA4 : Applied Cryptography_, focuses on both theoretical foundations and practical applications of cryptographic systems. Topics include classical and modern encryption algorithms, cryptanalysis techniques, public key infrastructure, digital signatures, secure communication protocols, and real-world security vulnerabilities.

## Installation Instructions for macOS

To work on the exercises in this repository, you will need Python 3.x, OpenSSL, and various development tools. Here's how to set up your environment:

### Prerequisites

```bash
# Install Python 3 (if not already installed)
brew install python3

# Install OpenSSL (for Labs 6 & 7)
brew install openssl

# Install GCC compiler for C programs
xcode-select --install

# Install Python packages
pip3 install numpy  # For Lab1 Hill cipher matrix operations
pip3 install pycryptodome  # For various cryptographic operations
```

### Running Lab Exercises

Each lab folder contains Python and/or C implementations. Generally:

```bash
# For Python-based labs (Lab1, Lab2, Lab3, Lab5)
cd Lab1
python3 caesar_cipher.py
python3 playfair_cipher.py
python3 hill_cipher.py

cd Lab2
python3 break.py  # Frequency analysis attack

cd Lab3
python3 task1.py  # Random number generation

cd Lab5/Task2
python3 automated_attack.py  # Padding oracle attack

# For C-based labs (Lab4, Lab6)
cd Lab4
gcc task1.c -o task1 -lcrypto
./task1

cd Lab6
gcc task1.c -o task1 -lcrypto -lssl
./task1

# For Lab7 TLS/SSL setup
cd AC_Lab7/volumes
python3 server.py  # HTTPS server
python3 mhttpsproxy.py  # Man-in-the-middle proxy

# For CTF challenges
cd "AC_CTF/Alphabet Roulette"
# Follow instructions in prompt.txt
```

### Docker Setup (Lab7)

Lab7 uses Docker for containerized TLS/SSL experiments:

```bash
cd AC_Lab7
docker-compose up -d
```

## CTF Challenges

The `AC_CTF` folder contains various cryptographic challenges covering:

- **Substitution Ciphers**: ROT13, Caesar, Atbash
- **Polyalphabetic Ciphers**: Vigenère, Playfair
- **Encoding Schemes**: Base64, Hexadecimal
- **Steganography**: Hidden messages in images and files
- **Modern Cryptography**: TLS certificates, digital signatures
- **Advanced Techniques**: Enigma machine simulation, Morse code

Each challenge includes:

- `prompt.txt`: Challenge description and hints
- Challenge files (encrypted messages, certificates, etc.)
- Solution files where applicable

## Key Concepts Covered

1. **Classical Cryptography**: Caesar, Vigenère, Playfair, Hill ciphers
2. **Cryptanalysis**: Frequency analysis, brute force, known-plaintext attacks
3. **Symmetric Key Cryptography**: DES, AES, block cipher modes (ECB, CBC)
4. **Public Key Cryptography**: RSA algorithm, key generation, digital signatures
5. **Secure Communication**: TLS/SSL, certificate authorities, HTTPS
6. **Security Vulnerabilities**: Padding oracle attacks, timing attacks, weak key generation
7. **Applied Security**: Real-world case studies and threat analysis

## Contributions

We welcome contributions to improve this repository! Here's how you can contribute:

1. **Bug Reports**: If you find any issues in the code or documentation, feel free to open an issue in the repository.
2. **Enhancements**: Submit pull requests to add new features, improve existing code, or update documentation.
3. **Suggestions**: Share your ideas by creating a discussion thread.

### Guidelines for Contributors

- Ensure your code follows Python best practices and PEP 8 style guidelines for Python code.
- For C code, follow standard C coding conventions and ensure proper memory management.
- Provide detailed commit messages and explanations for your changes.
- Test your code thoroughly before submitting a pull request.
- Include appropriate documentation and comments in your code.
- Do not commit sensitive information such as private keys or passwords.

Thank you for your contributions!

## License

This repository is licensed under the MIT License. See the [LICENSE](LICENSE) file for more details.

## Acknowledgments

Special thanks to the faculty and teaching assistants of UE23CS342AA4 for their guidance and support throughout the course. Their expertise in cryptographic systems and security analysis has been invaluable in understanding both theoretical concepts and practical implementations.

## Disclaimer

The cryptographic implementations in this repository are for educational purposes only. They may not include all security features required for production systems. Always use well-tested, industry-standard cryptographic libraries for real-world applications.
