def CeaserEncryption(text, shift):
    EncryptedText = ""
    for char in text:
        if char.isalpha():
            if char.isupper():
                EncryptedText += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                EncryptedText += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            EncryptedText += char 
    return EncryptedText


def CeaserDecryption(EncryptedText, shift):
    DecryptedText = ""
    for char in EncryptedText:
        if char.isalpha():
            if char.isupper():
                DecryptedText += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            else:
                DecryptedText += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
        else:
            DecryptedText += char
    return DecryptedText


text = input("Enter Your Message: ")
shift = int(input("Enter your Key: "))
EncryptedText = CeaserEncryption(text,shift)
print("Encrypted text for "+ text + " is: " + EncryptedText)
print("Do you want to decrypt code:")
print("1. Yes")
print("2. No")

choice = int(input("Enter your choice (1/2): "))

while(choice > 0):
    if(choice == 1):
        DecryptedText = CeaserDecryption(EncryptedText,shift)
        print("Decrypted Text for " + EncryptedText + " is: "+DecryptedText)
        break
    elif(choice == 2):
        break
    else:
        print("Invalid choice. Please select 1 or 2.")
        print("Do you want to decrypt code:")
        print("1. Yes")
        print("2. No")
        choice = int(input("Enter your choice (1/2): "))
        
