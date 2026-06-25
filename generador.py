import random
def gen_pass(size):
    elementos = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    password = ""
    for i in range(size):
        password += random.choice(elementos)
    return(password)