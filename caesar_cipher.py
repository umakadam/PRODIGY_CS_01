def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + shift) % 26 + base
            result += chr(shifted)
        else:
            result += char  # Keep non-alphabet characters unchanged
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)  # Reuse encryption logic by reversing shift

def main():
    print("Caesar Cipher Encryption/Decryption")
    choice = input("Do you want to (E)ncrypt or (D)ecrypt?\nEnter choice (E/D): ").strip().upper()
    message = input("Enter your message: ")
    shift = int(input("Enter shift value (integer): "))

    if choice == 'E':
        encrypted = encrypt(message, shift)
        print("Encrypted message:", encrypted)
    elif choice == 'D':
        decrypted = decrypt(message, shift)
        print("Decrypted message:", decrypted)
    else:
        print("Invalid choice. Please select 'E' or 'D'.")

if __name__ == "__main__":
    main()
