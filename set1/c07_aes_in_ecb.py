# Set 1 Challenge 7
# Task: Decrypt Base64-encoded content that has been encrypted using AES-128 in
# ECB mode under a key

from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import base64

KEY = 'YELLOW SUBMARINE'

def decrypt_aes_in_ecb(ciphertext: bytes, key: bytes) :
    cipher = AES.new(key, AES.MODE_ECB)
    plaintext = cipher.decrypt(ciphertext)
    return unpad(plaintext, AES.block_size).decode()

if __name__ == "__main__":
    with open ('data/7.txt', 'r', encoding = 'utf-8') as f:
        ciphertext = base64.b64decode(f.read().strip())
    key_raw = KEY.encode()
    plaintext = decrypt_aes_in_ecb(ciphertext, key_raw)
    print(plaintext)