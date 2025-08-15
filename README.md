# PRODIGY_CS_01
A python program that can encrypt and decrypt text using the Caesar Cipher algorithm. It allows users to input a message and a shift value to perform encryption and decryption.

## Caesar Cipher Encryption and Decryption
A simple Python implementation of the **Caesar Cipher** encryption and decryption algorithm. This classic cryptographic technique shifts each letter in the text by a fixed number of positions in the alphabet.

### Features
- Encrypts plaintext using Caesar Cipher
- Decrypts ciphertext back to readable text
- Handles both uppercase and lowercase letters
- Ignores non-alphabet characters (punctuation, numbers, etc.)
- User-friendly command-line interface

### Caesar Cipher Logic - How It Works
The Caesar Cipher shifts each character by a specified number of positions (called the *shift value*):

Example with shift = 3:  
`A → D`, `B → E`, ..., `X → A`, `Y → B`, `Z → C`

To decrypt, the process is reversed by using a negative shift.

### How to use
- **Encrypting a Message:**
1. Choose the option to encrypt.
2. Enter the message you want to encrypt.
3. Enter the shift value (a positive integer) to shift the letters.
4. The program will output the encrypted message.

- **Decrypting a Message:**
1. Choose the option to decrypt.
2. Enter the encrypted message.
3. Enter the shift value (the same value used for encryption).
4. The program will output the decrypted message.

### Usage
1. Download the `caesar_cipher.py` file.
2. Run the script using Python 3.
3. Follow the instructions provided to encrypt or decrypt messages.