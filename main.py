import re
import hashlib
import os
def check_pass_strength (password):
    if len(password) < 8:
        return 'weak password' #returns weak password if the password is too short
    has_lower= re.search(r'[a-z]',password)#lowercase letters
    has_upper= re.search(r'[A-Z]',password)#uppercase letters
    has_digits=re.search(r'[0-9]',password)#digits
    has_special=re.search(r'[!@#$%^&*(),.?":{}|<>]',password)#special characters
    score = sum([bool(has_lower), bool(has_upper), bool(has_digits), bool(has_special)])
    #calculates passwords score
    if score < 3:
        return 'weak password'
    if score == 3:
        return 'medium strength'
    if score > 3:
        return 'strong password'
def hash_password(password):
#generating salt 32 bit
    salt = os.urandom(32)
    # Hashing password with salt
    pwd_hash = hashlib.pbkdf2_hmac(
        "sha256", #algorithm
        password.encode(),  #Password as bits
        salt,               #salt
        100000     #number of iterations
    )
    return salt, pwd_hash

password = input("Enter a password: ").strip()
strength = check_pass_strength(password)

# salt and hash
salt, pwd_hash = hash_password(password)

# wright hash into log
with open("password_log.txt", "a", encoding="utf-8") as f:
    f.write(f"Password hash: {pwd_hash.hex()} "
            f"-> {strength} (salt: {salt.hex()})\n")

print(f"Password strength: {password} → {strength}")
