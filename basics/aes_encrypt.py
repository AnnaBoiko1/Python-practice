# An Advanced Encryption Standard method.

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad  #the text is a multiple of 16 bytes


def aes_encrypt(plaintext, key):
    key_bytes = bytes.fromhex(key)  # method converts a hexadecimal string into a bytes object. Each pair of hex digits represents one byte making it useful for decoding hexadecimal-encoded data.
    cipher = AES.new(key_bytes, AES.MODE_ECB)
    padded = pad(plaintext.encode(), AES.block_size)
    return cipher.encrypt(padded).hex()

print(aes_encrypt('THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG', '1b2b3c4d5e6f7a8b9c0d1e2a3b4c5d6e'))
