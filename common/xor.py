"""XOR helpers used throughout Cryptopals."""


def fixed_xor(a: bytes, b: bytes) -> bytes:
    """XOR two equal-length byte strings."""
    if len(a) != len(b):
        raise ValueError(f"length mismatch: {len(a)} != {len(b)}")
    return bytes(x ^ y for x, y in zip(a, b))


def repeating_key_xor(data: bytes, key: bytes) -> bytes:
    """XOR data against key, repeating the key as needed.

    Encryption and decryption are the same operation.
    """
    if not key:
        raise ValueError("key must be non-empty")
    return bytes(d ^ key[i % len(key)] for i, d in enumerate(data))


def single_byte_xor(data: bytes, key: int) -> bytes:
    """XOR every byte of data with a single byte value (0-255)."""
    if not 0 <= key <= 255:
        raise ValueError("key must be a single byte value")
    return bytes(d ^ key for d in data)