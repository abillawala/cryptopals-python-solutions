# Set 2 Challenge 9: Implement PKCS#7 padding
# Task: pad any block to a specific block length, by appending the number of 
# bytes of padding to the end of the block.
BLOCK_EX = 'YELLOW SUBMARINE'
EXPECTED = 'YELLOW SUBMARINE\x04\x04\x04\x04'
BLOCK_SIZE = 20

def pkcs7_pad(block: bytes, block_length: int) :
    padding_size = block_length - (len(block) % block_length)
    block += padding_size*bytes([padding_size])
    return block

# test
if __name__ == "__main__":
    result = pkcs7_pad(BLOCK_EX.encode(), BLOCK_SIZE)
    print(result)
    assert result.decode() == EXPECTED, "Output does not match the expected value"
    print("Challenge 9 passed")
