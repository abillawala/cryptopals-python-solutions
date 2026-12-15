What is it: 
Converting a hex string to base64, operating only on raw bytes.

Why it works: 
The binary sequence is the real data. Hex uses 4 bits per character and base64 uses 6 bits per character, they are just different groupings of the same binary sequence. Base64 processes data in 24-bit blocks (3 × 8 bits = 4 × 6 bits).

Why it matters for security:
Neither base64 nor hex are encryption. They hide nothing because they are public, reversible encodings with no key.

Takeaway:
Always decode to bytes/raw data first and then do the real work on bytes. Mixing up str and bytes can cause later bugs. I hit this when standard_b64encode returned bytes, not a string, so I had to decode it.
