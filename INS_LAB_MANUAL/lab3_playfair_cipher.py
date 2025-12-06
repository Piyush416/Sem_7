import string

def generate_playfair_matrix(key):
    key = key.upper().replace('J', 'I')
    matrix = []
    used = set()
    for char in key:
        if char in string.ascii_uppercase and char not in used:
            matrix.append(char)
            used.add(char)
    for char in string.ascii_uppercase:
        if char == 'J':
            continue
        if char not in used:
            matrix.append(char)
            used.add(char)
    return [matrix[i*5:(i+1)*5] for i in range(5)]

def preprocess_text(text):
    text = text.upper().replace('J', 'I')
    text = ''.join([c for c in text if c in string.ascii_uppercase])
    processed = ''
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'X'
        if a == b:
            processed += a + 'X'
            i += 1
        else:
            processed += a + b
            i += 2
    if len(processed) % 2 != 0:
        processed += 'X'
    return processed

def find_position(matrix, char):
    for i, row in enumerate(matrix):
        for j, c in enumerate(row):
            if c == char:
                return i, j
    return None, None

def playfair_encrypt(plaintext, matrix):
    ciphertext = ''
    for i in range(0, len(plaintext), 2):
        a, b = plaintext[i], plaintext[i+1]
        row1, col1 = find_position(matrix, a)
        row2, col2 = find_position(matrix, b)
        if row1 == row2:
            ciphertext += matrix[row1][(col1+1)%5] + matrix[row2][(col2+1)%5]
        elif col1 == col2:
            ciphertext += matrix[(row1+1)%5][col1] + matrix[(row2+1)%5][col2]
        else:
            ciphertext += matrix[row1][col2] + matrix[row2][col1]
    return ciphertext

def playfair_decrypt(ciphertext, matrix):
    plaintext = ''
    for i in range(0, len(ciphertext), 2):
        a, b = ciphertext[i], ciphertext[i+1]
        row1, col1 = find_position(matrix, a)
        row2, col2 = find_position(matrix, b)
        if row1 == row2:
            plaintext += matrix[row1][(col1-1)%5] + matrix[row2][(col2-1)%5]
        elif col1 == col2:
            plaintext += matrix[(row1-1)%5][col1] + matrix[(row2-1)%5][col2]
        else:
            plaintext += matrix[row1][col2] + matrix[row2][col1]
    return plaintext

def print_matrix(matrix):
    print("Playfair Matrix:")
    for row in matrix:
        print(' '.join(row))

def main():
    key = input("Enter encryption key: ")
    matrix = generate_playfair_matrix(key)
    print_matrix(matrix)
    plaintext = input("Enter plaintext to encrypt: ")
    processed = preprocess_text(plaintext)
    ciphertext = playfair_encrypt(processed, matrix)
    print(f"Encrypted text: {ciphertext}")
    decrypt_choice = input("Do you want to decrypt the text? (yes/no): ").strip().lower()
    if decrypt_choice == 'yes':
        decrypted = playfair_decrypt(ciphertext, matrix)
        print(f"Decrypted text: {decrypted}")
    else:
        print("Program terminated.")

if __name__ == "__main__":
    main()
