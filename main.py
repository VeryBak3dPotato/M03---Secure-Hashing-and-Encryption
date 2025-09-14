import hashlib
import os
import subprocess

def sha256_string(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

def sha256_file(filepath):
    sha256 = hashlib.sha256()
    with open(filepath, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b''):
            sha256.update(chunk)
    return sha256.hexdigest()

def caesar_encrypt(text, shift=3):
    result = ''
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def caesar_decrypt(text, shift=3):
    return caesar_encrypt(text, -shift)

def openssl_sign(message, priv_key_path, signature_path):
    with open('message.txt', 'w') as f:
        f.write(message)
    cmd = [
        'openssl', 'dgst', '-sha256', '-sign', priv_key_path,
        '-out', signature_path, 'message.txt'
    ]
    subprocess.run(cmd, check=True)
    os.remove('message.txt')

def openssl_verify(message, pub_key_path, signature_path):
    with open('message.txt', 'w') as f:
        f.write(message)
    cmd = [
        'openssl', 'dgst', '-sha256', '-verify', pub_key_path,
        '-signature', signature_path, 'message.txt'
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    os.remove('message.txt')
    return result.stdout.strip()

def main():
    print('Secure Hashing and Encryption App')
    print('1. SHA-256 Hash (String)')
    print('2. SHA-256 Hash (File)')
    print('3. Caesar Cipher Encrypt')
    print('4. Caesar Cipher Decrypt')
    print('5. Digital Signature (Sign)')
    print('6. Digital Signature (Verify)')
    choice = input('Select an option (1-6): ')

    if choice == '1':
        text = input('Enter string to hash: ')
        print('SHA-256:', sha256_string(text))
    elif choice == '2':
        path = input('Enter file path: ')
        if os.path.exists(path):
            print('SHA-256:', sha256_file(path))
        else:
            print('File not found.')
    elif choice == '3':
        text = input('Enter text to encrypt: ')
        shift = int(input('Enter shift (default 3): ') or '3')
        print('Encrypted:', caesar_encrypt(text, shift))
    elif choice == '4':
        text = input('Enter text to decrypt: ')
        shift = int(input('Enter shift (default 3): ') or '3')
        print('Decrypted:', caesar_decrypt(text, shift))
    elif choice == '5':
        message = input('Enter message to sign: ')
        priv_key = input('Enter private key path: ')
        signature = input('Enter output signature file path: ')
        try:
            openssl_sign(message, priv_key, signature)
            print('Message signed and saved to', signature)
        except Exception as e:
            print('Error signing message:', e)
    elif choice == '6':
        message = input('Enter message to verify: ')
        pub_key = input('Enter public key path: ')
        signature = input('Enter signature file path: ')
        try:
            result = openssl_verify(message, pub_key, signature)
            print('Verification result:', result)
        except Exception as e:
            print('Error verifying signature:', e)
    else:
        print('Invalid choice.')

if __name__ == '__main__':
    main()
