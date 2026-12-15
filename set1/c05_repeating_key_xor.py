# Set 1 Challenge 5: Implement repeating-key XOR
# Task: Encrypt a message with a repeating key XOR

STANZA = 'Burning \'em, if you ain\'t quick and nimble\nI go crazy when I hear a cymbal'
KEY = 'ICE'
EXPECTED = (
    '0b3637272a2b2e63622c2e69692a23693a2a3c6324202d623d63343c2a26226324272765272'
    'a282b2f20430a652e2c652a3124333a653e2b2027630c692b20283165286326302e27282f'
)
def encrypt_repeating_key_xor(text: str, key: str) :
    raw = bytes.fromhex(text.encode().hex())
    key_raw = bytes.fromhex(key.encode().hex())
    xor_combo = bytes(a^key_raw[i % len(key_raw)] for i,a in enumerate(raw))
    return xor_combo.hex()

# test
if __name__ == "__main__":
    result = encrypt_repeating_key_xor(STANZA, KEY)
    print(result)
    assert result == EXPECTED, "Output does not match the expected value"
    print("Challenge 5 passed")