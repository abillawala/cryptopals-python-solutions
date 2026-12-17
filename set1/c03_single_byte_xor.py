# Set 1 Challenge 3: Single-byte XOR cipher
# Task: Take XOR'd hex encoded string and find the key, decrypt the message
MESSAGE = '1b37373331363f78151b7f2b783431333d78397828372d363c78373e783a393b3736'
CHARACTER_FREQ = {
    ' ': 13.00,
    'e': 12.70, 't': 9.06,  'a': 8.17,  'o': 7.51,  'i': 6.97,
    'n': 6.75,  's': 6.33,  'h': 6.09,  'r': 5.99,  'd': 4.25,
    'l': 4.03,  'c': 2.78,  'u': 2.76,  'm': 2.41,  'w': 2.36,
    'f': 2.23,  'g': 2.02,  'y': 1.97,  'p': 1.93,  'b': 1.29,
    'v': 0.98,  'k': 0.77,  'j': 0.15,  'x': 0.15,  'q': 0.10,
    'z': 0.07
}

def single_byte_xor(raw: bytes, key: int) -> bytes:
    xor_combo = bytes(a^key for a in raw)
    return xor_combo

def scoring(text: bytes) :
    # Higher score means closer to English-like with penalization on 
    # non-printable bytes
    score = 0.0
    for byte in text:
        char = chr(byte).lower()

        if char in CHARACTER_FREQ:
            score += CHARACTER_FREQ[char]
        elif 32 <= byte <= 126:
            score += 0.0
        else:
            score -= 10.0
    return score

def break_single_byte_xor(ciphertext: bytes) :
    xor_candidates = []
    for key in range(256) :
        plaintext = single_byte_xor(ciphertext,key)
        xor_candidates.append((scoring(plaintext), key, plaintext))
    return max(xor_candidates)

# print(break_single_byte_xor(MESSAGE))
# We get (88, b"Cooking MC's like a pound of bacon")
# print(single_byte_xor(bytes.fromhex(MESSAGE),88))

if __name__ == "__main__":
    raw_data = bytes.fromhex(MESSAGE)
    score, key, plaintext = break_single_byte_xor(raw_data)
    print(score, key, plaintext)
    print(plaintext.decode())