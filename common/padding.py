"""PKCS#7 padding (RFC 5652, section 6.3)."""


class PaddingError(ValueError):
    """Raised when PKCS#7 padding is invalid."""


def pkcs7_pad(data: bytes, block_size: int = 16) -> bytes:
    """Pad data to a multiple of block_size.

    Always adds at least one byte: if data is already block-aligned,
    a full block of padding is appended.
    """
    if not 1 <= block_size <= 255:
        raise ValueError("block_size must be between 1 and 255")
    pad_len = block_size - (len(data) % block_size)
    return data + bytes([pad_len]) * pad_len


def pkcs7_unpad(data: bytes, block_size: int = 16) -> bytes:
    """Validate and strip PKCS#7 padding.

    Raises PaddingError if the padding is invalid. (You'll use this
    behavior as the "oracle" in challenge 17.)
    """
    if not data or len(data) % block_size != 0:
        raise PaddingError("data length is not a positive multiple of block size")
    pad_len = data[-1]
    if not 1 <= pad_len <= block_size:
        raise PaddingError("invalid padding length")
    if data[-pad_len:] != bytes([pad_len]) * pad_len:
        raise PaddingError("invalid padding bytes")
    return data[:-pad_len]