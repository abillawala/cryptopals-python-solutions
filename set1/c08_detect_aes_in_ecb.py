# Set 1 Challenge 8
# Task: Detect which hex-encoded ciphertext has been encrypted with ECB

from Crypto.Cipher import AES

# split ciphertext into 16 byte blocks
def byte_blocks(ciphertext: bytes) :
    return [ciphertext[i : i + AES.block_size] for i in 
            range(0, len(ciphertext), AES.block_size)]

# finds number of duplicate blocks
def repeating_blocks(ciphertext: bytes) :
    blocks = byte_blocks(ciphertext)
    duplicates = len(blocks)
    for i,b in enumerate(blocks) :
        if b not in blocks[i+1:] :
            duplicates -= 1
    return duplicates

def detect_ecb(filename: str) :
    most_repetition = []
    with open(f'{filename}', 'r', encoding = 'utf-8') as f :
        lines = f.readlines()
    for index, line in enumerate(lines):
        clean_line = bytes.fromhex(line.strip())
        most_repetition.append((repeating_blocks(clean_line), index+1))
    duplicates, index = max(most_repetition)
    return duplicates, index, lines[index-1]

if __name__ == "__main__":
    print(detect_ecb('data/8.txt'))