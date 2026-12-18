## Challenge 9
What is it: 
Pad any block to a specific block length, by appending the number of bytes of padding to the end of the block.

Why it works: 
AES only handles whole 16-byte blocks, so a message of any other length has to be extended before it can be encrypted. PKCS#7 appends n bytes that each have the value n, where n = block_length - (length % block_length). That one formula covers every case. A short block gets the missing bytes, a longer message gets padded up to the next multiple, and a message that's already a whole number of blocks gets a full extra block of padding (sixteen \x10 bytes). The last byte always tells the receiver how many bytes to strip, so the padding can be removed with no ambiguity. If a full block got no padding, a final \x01 could be either padding or real data, and the receiver couldn't tell which.

Why it matters for security:
Padding isn't secret and doesn't add security. It's a public, fixed rule, and it exists so block ciphers can handle any length. But it's part of the encryption scheme, so mistakes in it cause real problems. Padding that can't be reversed unambiguously corrupts the message, and unpadding has to check that the padding is valid and not just trust the last byte. Padding also doesn't hide the message length exactly, since the ciphertext length is a multiple of 16 that reveals roughly how long the message was.

Takeaway:
Edge cases define a correct implementation. The challenge's example (a short block) passed with a simple version, but it was wrong for blocks that were already full or longer than the block length. Testing boundary lengths (0, 15, 16, 17, 32) is what exposed that.