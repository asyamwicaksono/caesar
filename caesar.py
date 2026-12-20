ciphertext = input("Enter the ciphertext:")

for shift in range(26):
    result = ""

    for char in ciphertext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            decoded = chr((ord(char) - base - shift) % 26 + base)
            result += decoded
        else:
            result += char

    print(shift, result)
