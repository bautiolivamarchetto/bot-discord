from bot_logic import gen_pass

length = int(input("Enter pass length: "))
password = gen_pass(length)

print("Your password is:", password)