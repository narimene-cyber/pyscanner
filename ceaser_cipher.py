def ceasar(message, key, mode):
    result = ''
    if mode == "decrypt":
        key = -key
    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + key) % 26 + base)
        else:
            result += char
    return result


message = input("enter your message: ")
key = int(input("enter your key: "))
mode = input("Encrypt or decrypt? (e/d): ").strip().lower()

if mode in ("e", "encrypt", "encryption"):
    mode = "encrypt"
elif mode in ("d", "decrypt", "decryption"):
    mode = "decrypt"
else:
    print("invalid option.")
    exit()

print(f"{'encrypted' if mode == 'encrypt' else 'decrypted'} message: {ceasar(message, key, mode)}")
