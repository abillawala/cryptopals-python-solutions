# Set 1 Challenge 2: Fixed XOR
# Task: Write a function that takes two equal-length buffers and produces their XOR combination.

BUFFER_1 = '1c0111001f010100061a024b53535009181c'
BUFFER_2 = '686974207468652062756c6c277320657965'
EXPECTED_XOR = '746865206b696420646f6e277420706c6179'

def fixed_xor(buf1, buf2) :
    b1 = bytes.fromhex(buf1)
    b2 = bytes.fromhex(buf2)

    # check valid input of same length buffers
    if(len(b1) != len(b2)) :
        raise ValueError('Invalid Input: must be equal-length')

    xor_combo = bytes(a^b for a,b in zip(b1, b2))
    return xor_combo.hex()

# test
if __name__ == "__main__":
    result = fixed_xor(BUFFER_1,BUFFER_2)
    print(result)
    assert result == EXPECTED_XOR, "Output does not match the expected value"
    print("Challenge 2 passed")