# cryptopals-python-solutions
Working through Cryptopals to learn applied cryptography

## Layout
 
| Path | Contents |
|---|---|
| `common/` | Reusable helpers (XOR, PKCS#7 padding, AES modes, MT19937) |
| `set1/`, `set2/`, `set3/` | One script per challenge |
| `tests/` | Unit tests for the shared code |
| `notes/` | Short write-ups: what each attack is, why it works, how to prevent it |
 
Rule I'm following: a library may provide the raw AES block operation, but modes (CBC, CTR) and attacks are my own implementations.
 
## Running
 
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest
python -m set1.c01_hex_to_base64   # run challenges as modules from the repo root
```

## Progress Table
### Set 1
| Challenge | Topic | Status | Takeaway |
| --- | --- | --- | --- |
| 1 | hex to base 64 | ☑ | Hex and base64 are encodings of the same raw bytes, not encryption
| 2 | fixed XOR | ☑ | XOR is reversible
| 3 | single-byte XOR cipher | ☑ | single-byte XOR with fixed key is vulnerable to frequency analysis
| 4 | detect single-character XOR | ☑ | data noise is no proper defense
| 5 | implement repeating-key XOR | ☑ | Repeating keys is based in single-byte XOR
| 6 | break repeating-key XOR | ☑ | Repeating keys leaves encryption vulnerable to known pattern analysis
| 7 | AES in ECB mode | ☑ | ECB mode is generally weak
| 8 | detect AES in ECB mode | ☑ | cipher's output shouldn't reveal anything about the structure of the input.

### Set 2
| Challenge | Topic | Status | Takeaway |
| --- | --- | --- | --- |
| 9 | implement PKCS#7 padding | ☑ | Padding isn't a security enhancer, it exists so block ciphers can handle any length
| 10 | implement CBC mode | ☐ | 
| 11 | An ECB/CBC mode | ☐ |
| 12 | byte-at-a-time ECB decryption (simple) | ☐ |
| 13 | ECB cut and paste | ☐ |
| 14 | byte-at-a-time ECB decryption (harder) | ☐ | 
| 15 | PKCS#7 padding validation | ☐ | 
| 16 | CBC bitflipping attacks | ☐ |

## Write-ups
 
- [Set 1 notes](notes/set1.md)
- [Set 2 notes](notes/set2.md)