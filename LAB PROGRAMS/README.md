# CSA5105 Lab Programs

**Vino Aldrin E** · Reg. No. 192511481

| No. | Program | C | Python | Output |
|---|---|---|---|---|
| 1 | Caesar cipher, k from 1 to 25 | [caesar.c](Expt%20-%2001%20Caesar%20Cipher/caesar.c) | [caesar.py](Expt%20-%2001%20Caesar%20Cipher/caesar.py) | [C](Expt%20-%2001%20Caesar%20Cipher/caesar-c-output.png) · [Python](Expt%20-%2001%20Caesar%20Cipher/caesar-python-output.png) |
| 2 | Monoalphabetic substitution cipher | [mono.c](Expt%20-%2002%20Monoalphabetic%20Cipher/mono.c) | [mono.py](Expt%20-%2002%20Monoalphabetic%20Cipher/mono.py) | [C](Expt%20-%2002%20Monoalphabetic%20Cipher/mono-c-output.png) · [Python](Expt%20-%2002%20Monoalphabetic%20Cipher/mono-python-output.png) |
| 3 | Playfair cipher with a 5 x 5 matrix | [playfair.c](Expt%20-%2003%20Playfair%20Cipher/playfair.c) | [playfair.py](Expt%20-%2003%20Playfair%20Cipher/playfair.py) | [C](Expt%20-%2003%20Playfair%20Cipher/playfair-c-output.png) · [Python](Expt%20-%2003%20Playfair%20Cipher/playfair-python-output.png) |
| 4 | Polyalphabetic substitution cipher | [vigenere.c](Expt%20-%2004%20Polyalphabetic%20Cipher/vigenere.c) | [vigenere.py](Expt%20-%2004%20Polyalphabetic%20Cipher/vigenere.py) | [C](Expt%20-%2004%20Polyalphabetic%20Cipher/vigenere-c-output.png) · [Python](Expt%20-%2004%20Polyalphabetic%20Cipher/vigenere-python-output.png) |
| 5 | Affine Caesar cipher, limits on a and b | [affine.c](Expt%20-%2005%20Affine%20Caesar%20Cipher/affine.c) | [affine.py](Expt%20-%2005%20Affine%20Caesar%20Cipher/affine.py) | [C](Expt%20-%2005%20Affine%20Caesar%20Cipher/affine-c-output.png) · [Python](Expt%20-%2005%20Affine%20Caesar%20Cipher/affine-python-output.png) · parts (a), (b): [C](Expt%20-%2005%20Affine%20Caesar%20Cipher/affine-c-output-2.png) · [Python](Expt%20-%2005%20Affine%20Caesar%20Cipher/affine-python-output-2.png) |
| 6 | Breaking an affine cipher (B and U most frequent) | [breakaffine.c](Expt%20-%2006%20Breaking%20an%20Affine%20Cipher/breakaffine.c) | [breakaffine.py](Expt%20-%2006%20Breaking%20an%20Affine%20Cipher/breakaffine.py) | [C](Expt%20-%2006%20Breaking%20an%20Affine%20Cipher/breakaffine-c-output.png) · [Python](Expt%20-%2006%20Breaking%20an%20Affine%20Cipher/breakaffine-python-output.png) |
| 7 | Decrypting a simple substitution ciphertext | [substitution.c](Expt%20-%2007%20Simple%20Substitution%20Decryption/substitution.c) | [substitution.py](Expt%20-%2007%20Simple%20Substitution%20Decryption/substitution.py) | [C](Expt%20-%2007%20Simple%20Substitution%20Decryption/substitution-c-output.png) · [Python](Expt%20-%2007%20Simple%20Substitution%20Decryption/substitution-python-output.png) |
| 8 | Monoalphabetic cipher with a keyword (CIPHER) | [keyword.c](Expt%20-%2008%20Keyword%20Cipher/keyword.c) | [keyword.py](Expt%20-%2008%20Keyword%20Cipher/keyword.py) | [C](Expt%20-%2008%20Keyword%20Cipher/keyword-c-output.png) · [Python](Expt%20-%2008%20Keyword%20Cipher/keyword-python-output.png) |
| 9 | PT-109 message in Playfair code | [pt109.c](Expt%20-%2009%20PT-109%20Playfair%20Message/pt109.c) | [pt109.py](Expt%20-%2009%20PT-109%20Playfair%20Message/pt109.py) | [C](Expt%20-%2009%20PT-109%20Playfair%20Message/pt109-c-output.png) · [Python](Expt%20-%2009%20PT-109%20Playfair%20Message/pt109-python-output.png) |
| 10 | Playfair with the matrix given in the question | [matrix.c](Expt%20-%2010%20Playfair%20with%20a%20Given%20Matrix/matrix.c) | [matrix.py](Expt%20-%2010%20Playfair%20with%20a%20Given%20Matrix/matrix.py) | [C](Expt%20-%2010%20Playfair%20with%20a%20Given%20Matrix/matrix-c-output.png) · [Python](Expt%20-%2010%20Playfair%20with%20a%20Given%20Matrix/matrix-python-output.png) |

The screenshots show the programs run in the online compiler [OnlineGDB](https://www.onlinegdb.com), with the code on the left and the output on the right.

**Notes**

- Program 5: b has no limits. a cannot be 0, 2, 4, 6, 8, 10, 12, 13, 14, 16, 18, 20, 22 or 24, because gcd(a, 26) must be 1.
- Program 6: the question gives only the two letters, so the ciphertext is a sample made with a = 3 and b = 15.
- Program 7: the program finds e, t and h from the frequencies. The other letters were found by completing words and are stored in the program.
- Program 9: the question does not give the key. It is ROYAL NEW ZEALAND NAVY. The sender left the double letter TT unchanged.
