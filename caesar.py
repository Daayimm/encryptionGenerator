
def encrypt(message,key):
    result_msg =''
    
    for c in message:
        position = (ord(c)-65)  #65 is the ascii code for A
        if c == ' ':
            result_msg += c
        else:
            new_letter = chr((position + key) % 26 + 65)
        
            result_msg += new_letter
    return result_msg


def decrypt(encrypted_message,key):
    result_msg = ''
    
    for c in encrypted_message:
        position = (ord(c)-65)  #65 is the ascii code for A
        if c == ' ':
            result_msg += c
        else:
            new_letter = chr((position - key) % 26 + 65)
        
            result_msg += new_letter
    return result_msg
    
if __name__ == '__main__':
    print(encrypt('ABC',3))
    my_name = 'HELLO MY NAME IS DAAYIM'
    encrypted = encrypt('HELLO', 5)                                                               
    print(decrypt(encrypted, 5))
    
    encrypted2 = encrypt(my_name,5)
    print(encrypted2)
    print(decrypt(encrypted2,5))
    