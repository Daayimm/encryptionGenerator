
def encrypt(message):
    resultMsg = ''
     
    for c in message:
        position = ord(c) - 65
        
        if c == ' ':
            resultMsg += c
        else:
            new_letter = chr((25 - position)+65 )
            resultMsg += new_letter
    return resultMsg
    





if __name__ == '__main__':
    
    
    msg = 'MY NAME IS DAAYIM MUSTAPHA'
    encryptedMsg = encrypt(msg)
    print(encryptedMsg)
    decrypted = encrypt(encryptedMsg)
    print(decrypted)
    
    
    
    
# TODO: add supprot for lowercase characters











# def decrypt(message):
#     resultMsg = ''
     
#     for c in message:
#         position = ord(c) - 65
        
#         if c == ' ':
#             resultMsg += c
#         else:
#             new_letter = chr((position - 25) % 26 )
#             resultMsg += new_letter
#     return resultMsg
        
    
    
    
    



