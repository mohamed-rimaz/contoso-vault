
# getting inputs from an user 
message: str = input("Message: ")
key: int = int(input("Key: "))

# 'str' -> STRING (words)
# 'int' -> INTEGER (whole numbers)

ALPHABET_SIZE : int =26

# shifting characters
def shift_char(character: str, key: int) -> str:

    # conversion of the capital text
    if character >= "A" and character <= "Z":
        shifted: int = ord(character) + key

        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE

        if shifted < ord("A"):
            shifted += ALPHABET_SIZE
        return chr(shifted)

    # conversion of the simple letter text
    elif character >= "a" and character <= "z":
        shifted: int = ord(character) + key

        if shifted > ord("z"):
            shifted -= ALPHABET_SIZE

        if shifted < ord("a"):
            shifted += ALPHABET_SIZE

        return chr(shifted)

    # conversion of the non alphabet text
    else:
        return character

#encryption function
def encrypt(message: str,key: int) -> str:

    ciphertext: str = ""
    #  CONVERSION OF NORMAL TEXT INTO CIPHER TEXT
    for character in message:
        ciphertext += shift_char(character, key)
    return ciphertext

# calling the function for the ciphertext part
# storing the encyrpted message into a variable
ciphertext = encrypt(message,key)
print("THE CIPHERTEXT :",ciphertext)


#calling the function for the actual message /decryption
#plain_text: str = encrypt(ciphertext,-key) passing the already encrypted message and the negative of key to decrypt it

def decrypt(ciphertext: str, key: int) -> str:
   
    return encrypt(ciphertext, -key)


plain_text = decrypt(ciphertext,key)
print("THE PLAIN TEXT :",plain_text)


assert plain_text == message

