# Set 1 Challenge 4: Detect single-character XOR
# Task: Find the string that has been encrypted by single-character XOR.

from set1.c03_single_byte_xor import break_single_byte_xor

def detect_single_char_xor(filename: str) :
    best_scoring = []
    with open(f'{filename}', 'r', encoding='utf-8') as f:
        for index, line in enumerate(f):
            clean_line = line.rstrip()
            best_scoring.append((index, 
                                break_single_byte_xor(bytes.fromhex(clean_line))))
    return max(best_scoring, key=lambda item: item[1][0])

# test
if __name__ == "__main__":
    index, (score, key, plaintext) = detect_single_char_xor('data/4.txt')
    print(index, score, key, plaintext.decode().strip())