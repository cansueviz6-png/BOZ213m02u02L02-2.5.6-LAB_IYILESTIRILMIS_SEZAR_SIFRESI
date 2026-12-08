# Improved Caesar Cipher
# Ask for the text to encrypt
text = input("Enter your message: ")
# Keep asking until the shift value is valid
shift = 0
while shift == 0:
    try:
        shift = int(input("Enter the shift value (1..25): "))
        if shift not in range(1, 26):
            raise ValueError
    except ValueError:
        shift = 0
    if shift == 0:
        print("Incorrect shift value!")
cipher = ''
for char in text:
    # Is it a letter?
    if char.isalpha():
        # Shift its code
        code = ord(char) + shift
        # Find the code of the first letter (upper or lower case)
        if char.isupper():
            first = ord('A')
        else:
            first = ord('a')
        # Make the correction
        code -= first
        code %= 26
        # Add the encoded character to the message
        cipher += chr(first + code)
    else:
        # Add the original character to the message
        cipher += char

print(cipher)
