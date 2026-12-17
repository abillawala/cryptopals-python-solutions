# Set 1 Challenge 6
# Task: Decrypt a file that has been base64'd after being encrypted with 
# repeating-key XOR.
import base64
from set1.c02_fixed_xor import fixed_xor 
from set1.c03_single_byte_xor import break_single_byte_xor, scoring
from set1.c05_repeating_key_xor import encrypt_repeating_key_xor

KEYSIZE = [i for i in range(2,41)]
STRING_1 = 'this is a test'
STRING_2 = 'wokka wokka!!!'
EXPECTED_DISTANCE = 37

# Function to compute the edit distance/Hamming distance between two strings
def hamming_distance(byte_1: bytes, byte_2: bytes) -> int :
    #return int.from_bytes(fixed_xor(byte_1, byte_2)).bit_count()
    return sum((a ^ b).bit_count() for a, b in zip(byte_1,byte_2))


# normalize the edit distance using 4 key_size blocks worth of bytes
def normalize_distance(data: bytes, key_size: int) :
    distance = 0
    for i in range(10):
        distance += hamming_distance(data[i*key_size:(i+1)*key_size], 
                    data[(i+1)*key_size:(i+2)*key_size])
    return (distance / (10*key_size))
    
# Find the key sizes with the 2-3 smallest normalized edit distancees
def smallest_normalized_distance(data: bytes, key_sizes: list) :
    normalized_distances = [(normalize_distance(data, i), i) for i in key_sizes]
    return sorted(normalized_distances)[:3]

# break the ciphertext into blocks of the key size length and transpose
def transpose_blocks(data: bytes, key_size: int) :
    return [data[i::key_size] for i in range(key_size)]

# Solve each block as if it was single-character XOR
def find_key(blocks: list, key_size: int) :
    true_key =[]
    for b in blocks :
        score, key, plaintext = break_single_byte_xor(b)
        true_key.append(key)
    return bytes(true_key)

# break repeating key xor
def break_repeating_key_xor(data: bytes, key_sizes: list) :
    possible_key_sizes = smallest_normalized_distance(data, key_sizes)
    possible_keys = []
    for _, size in possible_key_sizes :
        possible_keys.append(find_key(transpose_blocks(data, size), size))
    # Out of 3 possible keys which is the most english like
    scoring_decryption = []
    for key in possible_keys :
        scoring_decryption.append((key, scoring(encrypt_repeating_key_xor(data, key))))
    true_key, _ = max(scoring_decryption, key=lambda item: item[1])
    return true_key, encrypt_repeating_key_xor(data, true_key)


# test
if __name__ == "__main__":
    edit_distance = hamming_distance(STRING_1.encode(),STRING_2.encode())
    assert edit_distance == EXPECTED_DISTANCE, "Output does not match the expected value"
    with open('data/6.txt', 'r', encoding='utf-8') as f :
        ciphertext = f.read().strip()
        raw_ciphertext = base64.b64decode(ciphertext)
        key, plaintext = break_repeating_key_xor(base64.b64decode(ciphertext), KEYSIZE)
        print('Key: ' + key.decode())
        print(plaintext.decode())