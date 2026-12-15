# Set 1 Challenge 1: Convert hex to base64
import base64

HEX_INPUT = "49276d206b696c6c696e6720796f757220627261696e206c696b65206120706f69736f6e6f7573206d757368726f6f6d"
EXPECTED = "SSdtIGtpbGxpbmcgeW91ciBicmFpbiBsaWtlIGEgcG9pc29ub3VzIG11c2hyb29t"

def hex_to_base64(hex_str: str) -> str:
    raw_bytes = bytes.fromhex(hex_str)
    base64_encoded = base64.standard_b64encode(raw_bytes)
    base64_decoded = bytes.decode(base64_encoded)

    return base64_decoded

# test
if __name__ == "__main__":
    result = hex_to_base64(HEX_INPUT)
    print(result)
    assert result == EXPECTED, "Output does not match the expected value"
    print("Challenge 1 passed")