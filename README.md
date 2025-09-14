# Secure Hashing and Encryption App

This Python app provides three main functionalities:

1. **SHA-256 Hash Generator**
   - Generate SHA-256 hashes for input strings or files.

2. **Simple Substitution Cipher (Caesar Cipher)**
   - Encrypt or decrypt input text using a Caesar cipher.

3. **Digital Signature Simulation (OpenSSL)**
   - Sign and verify messages using OpenSSL to simulate digital signatures.

## Requirements
- Python 3.x
- OpenSSL (should be available on most systems)

## Usage
Run the app and follow the prompts to select a function:
- Hash a string or file
- Encrypt or decrypt text
- Sign or verify a message

## Files
- `main.py`: Main application logic
- `README.md`: This documentation

## Notes
- For digital signatures, OpenSSL is called via command line. Ensure it is installed and available in your PATH.
- The Caesar cipher uses a default shift of 3, but you can specify a different shift.
