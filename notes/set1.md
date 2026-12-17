## Challenge 1
What is it: 
Converting a hex string to base64, operating only on raw bytes.

Why it works: 
The binary sequence is the real data. Hex uses 4 bits per character and base64 uses 6 bits per character, they are just different groupings of the same binary sequence. Base64 processes data in 24-bit blocks (3 × 8 bits = 4 × 6 bits).

Why it matters for security:
Neither base64 nor hex are encryption. They hide nothing because they are public, reversible encodings with no key.

Takeaway:
Always decode to bytes/raw data first and then do the real work on bytes. Mixing up str and bytes can cause later bugs. I hit this when standard_b64encode returned bytes, not a string, so I had to decode it.

## Challenge 2
What is it: 
Taking two equal-length buffers and produces their XOR combination.

Why it works: 
XOR works on each pair of bytes at the same position, comparing them bit by bit which is just modulo 2 addition. We are comparing 0s and 1s and outputting 1 where bits differ and 0 where they match.

Why it matters for security:
XOR is its own inverse (A^K)^K = A. The same operation encrypts and decrypts, which is why its the core of stream ciphers and the one-time pad. With a a random key that is as long as the message and never reused, XOR is secret.

Takeaway:
XOR is reversible and simple, so security rests on the key.

## Challenge 3
What is it: 
Breaking a single-byte XOR cipher by trying every key and scoring each result.

Why it works: 
There are only 256 keys, and the correct one is the only one that produced text with English-like frequencies.

Why it matters for security:
This type of encryption with a single-byte is searchable in finite time. Any cipher that leaks the statistics (a fixed key maps each pliantext byte to the same ciphertext byte everytime) of the plaintext is vulernable to frequency analysis.

Takeaway:
The scoring function gives us our more likely decryptions of the public encrypted message.

## Challenge 4
What is it: 
Finding the line of hex encoded string in a file of hex strings, that has been encrypted by single-character XOR.

Why it works: 
The seach is small so the real line stands out. There are about 256 keys and 327 lines, a computer can do this instantly. The other lines are random bytes that add noise, the real line decrypts to text with English-like frequencies, so its best score is far above the rest.

Why it matters for security:
Lists of single-byte encrypted hex codes is searchable. Flooding a encrypted message with noise doesn't necessarily protect it. The scoring function was able to find it automatically, the encrypted line. We have established that single byte xor is a weak cipher, but a weak cipher with noise doesn't improve the defense.

Takeaway:
A good scoring function turns finding one weakly encrypted message in a pile of data into a cheap automated search. Plaintext structure leaks through ciphers that don't hide it. I also found out why max needs a key function when each entry is a nested tuple.

## Challenge 5
What is it: 
Encrypting plaintext using a repeating key XOR cipher.

Why it works: 
XOR works on each pair of bytes, iterating through the raw data of the plaintext and looping through the raw data of the key. Byte i of the plaintext is XORed with byte i % len(key) of the key. Decryption is the same operation, since XOR undoes itself.

Why it matters for security:
A key of length n splits the message into n interleaved streams, each encrypted with a single-byte XOR key. That means once the key length is known, the cipher reduces to n copies of the challenge 3 problem. The key is shorter than the message, so it's reused, and the plaintext's statistics leak. The unbreakable version, the one-time pad, needs a random key as long as the message that is never reused.

Takeaway:
Repeating the key trades away XOR's security for convenience.

## Challenge 6
What is it: 
Breaking the repeating key xor.

Why it works: 
- For every random byte the normalized hamming distance for random is 4 because there are 8 bits in a byte and each bit matches by chance half the time. The plaintext is known to be in English and the normalized hamming distance for the structured english will be less than 4. Because the normalized hamming distance for the right key length blocks and the normalized hamming distance for the ciphertext blocks of the right key length should be equal, we normalize the hamming distance of different key lengths blocks of the ciphertext and should expect to get a less than random number.
  - Note that I had to change the number of comparisons inorder to reduce noise and produce the decrypted text.
- Then for the possible key lengths we break our cipher text into blocks that contain the text with same positions in their own blocks. Using the frequency analysis we find a key that is the most english like.
- For our most likely key lengths and keys we decrypt and using the scoring analysis we return the key that produces the most english-like decryption.

Why it matters for security:
A repeating key leaks its own length through the statistics of the ciphertext. Once the length is known, the cipher reduces to n independent single-byte XOR problems that frequency analysis breaks easily. Only a random key as long as the message, never reused, avoids this.

Takeaway:
Repeating the key trades away XOR's security for convenience. Breaking the key length first made the rest a repeat of challenge 3.