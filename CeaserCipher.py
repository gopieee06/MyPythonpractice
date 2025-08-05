def encrypt(txt,key):
    msg.append()
    pass
def descrypt(txt,key):
    pass
import string
alphabets = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
alp = list(alphabets)
print("Enter your choice \n------------------")
choice = int(input("1 ---> Encryption \n0 ---> Descrytion \n"))
end = False
msg = []
while not end:
    if choice == 1 :
       new_msg =  input("Enter the messege to encrypt :")
       key = int(input("Enter key value:"))
       encrypt(txt,key)
    elif choice == 0:
        new_msg =  input("Enter the messege to desncrypt :")
        key = int(input("Enter key value:"))
        denscrypt(txt,key)
    else:
        print("Wrong input Enter (0/1)")
        exit()