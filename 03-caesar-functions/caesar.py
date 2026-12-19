
# getting inputs from an user 
message: str = input("Message: ")
key: int = int(input("Key: "))

# 'str' -> STRING (words)
# 'int' -> INTEGER (whole numbers)

ALPHABET_SIZE : int =26

# shifting characters
def shift_char(character: str, key: int) -> str:

    #using a if gate to catch the all the non alphabetic characters
    if not character.isalpha():
        return character
    
    #isupper is used to check whether the char is an uppercase text
    if character.isupper():
        # calculate the position of the alphabet
        position :int = ord(character) - ord("A")

        # wrap around
        shifted_position :int =(position + key) % ALPHABET_SIZE

        #shifted -> cipher
        shifted_character : str = chr(ord("A") + shifted_position) 

        return shifted_character

    #no need of using another elif or if statement by using islower cuz the rest of the code is gonna be lowercase letters
    else:
            # calculate the position of the alphabet
            position :int = ord(character) - ord("a")
    
            # wrap around 
            shifted_position :int =(position + key) % ALPHABET_SIZE
    
            #shifted -> cipher
            shifted_character : str = chr(ord("a") + shifted_position) 

            return shifted_character

    # old code for shifting
    # shifted = ord(character)+key
    # if shifted > ord("Z"):
    #     shifted -= ALPHABET_SIZE
    # return chr(shifted)

    
#the main encryption function
def encrypt(message: str,key: int) -> str:
    ciphertext: str = ""
    #  CONVERSION OF NORMAL TEXT INTO CIPHER TEXT
    for character in message:
        ciphertext += shift_char(character, key)
    return ciphertext

#calling the function for the actual message /decryption
#plain_text: str = encrypt(ciphertext,-key) passing the already encrypted message and the negative of key to decrypt it
def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)


# calling the function for the ciphertext part & storing the encyrpted message into a variable
ciphertext :str = encrypt(message,key)

print("Ciphertext :", ciphertext)

plain_text :str = decrypt(ciphertext,key)
print("Plaintext:",plain_text)


assert plain_text == message

