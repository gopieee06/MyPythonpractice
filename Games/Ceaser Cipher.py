def encryption(plain_text,shift_key):
    cipher_text = ''
    for char in plain_text:
        if char in alphabets:
            position = alphabets.index(char)
            new_position = ( position + shift_key ) % 26
            cipher_text += alphabets[new_position]
        else:
            cipher_text += char
    print(f"Here is the new text after 'Encryption':\n '{cipher_text}' ")
def discryption(cipher_text,shift_key):
    plain_text = ""
    for char in cipher_text:
        if char in alphabets:
            position = alphabets.index(char)
            new_position = ( position - shift_key ) % 26
            plain_text += alphabets[new_position]
        else:
            plain_text += char
    print(f"Here is the new text after 'Discryption':\n '{plain_text}' ")
alphabets = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
end = False
while not end:
    what_to_do = int(input("Enter '1' for encription '0' for discryption :\n"))
    if what_to_do == 1:
        text = input("Type your message:\n\n").lower()
        shift_key = int(input("Enter the Key:\n\n"))
        encryption(text,shift_key)
    elif what_to_do == 0 :
        text = input("Type your message:\n\n").lower()
        shift_key = int(input("Enter the Key:\n\n"))
        discryption(text,shift_key)
    else:
        print("Wrong input!!!")
    paly_again = input("Type 'Y' to continue, 'N' for exit:\n").upper()
    if paly_again=="N":
        end = True
        print("Have a Nice day!!!\nThank You!!!")