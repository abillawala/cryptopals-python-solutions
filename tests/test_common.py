import pytest

from common.padding import PaddingError, pkcs7_pad, pkcs7_unpad
from common.xor import fixed_xor, repeating_key_xor, single_byte_xor


def test_fixed_xor_cryptopals_vector():
    a = bytes.fromhex("1c0111001f010100061a024b53535009181c")
    b = bytes.fromhex("686974207468652062756c6c277320657965")
    assert fixed_xor(a, b).hex() == "746865206b696420646f6e277420706c6179"


def test_fixed_xor_length_mismatch():
    with pytest.raises(ValueError):
        fixed_xor(b"ab", b"abc")


def test_repeating_key_xor_roundtrip():
    msg = b"Burning 'em, if you ain't quick and nimble"
    assert repeating_key_xor(repeating_key_xor(msg, b"ICE"), b"ICE") == msg


def test_single_byte_xor_roundtrip():
    assert single_byte_xor(single_byte_xor(b"hello", 42), 42) == b"hello"


def test_pad_cryptopals_vector():
    assert pkcs7_pad(b"YELLOW SUBMARINE", 20) == b"YELLOW SUBMARINE\x04\x04\x04\x04"


def test_pad_full_block_when_aligned():
    assert pkcs7_pad(b"A" * 16) == b"A" * 16 + b"\x10" * 16


def test_unpad_cryptopals_valid_vector():
    assert pkcs7_unpad(b"ICE ICE BABY\x04\x04\x04\x04") == b"ICE ICE BABY"


def test_unpad_roundtrip():
    for n in range(0, 40):
        data = b"A" * n
        assert pkcs7_unpad(pkcs7_pad(data)) == data


@pytest.mark.parametrize(
    "bad",
    [
        b"ICE ICE BABY\x05\x05\x05\x05",
        b"ICE ICE BABY\x01\x02\x03\x04",
        b"A" * 15 + b"\x00",
        b"",
    ],
)
def test_unpad_rejects_invalid(bad):
    with pytest.raises(PaddingError):
        pkcs7_unpad(bad)