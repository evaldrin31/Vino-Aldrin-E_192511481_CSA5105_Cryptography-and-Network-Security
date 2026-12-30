# CSA5105 – Cryptography and Network Security

**Vino Aldrin E** · Reg. No. 192511481 · B.Tech CSE
SIMATS School of Engineering, Chennai
HS1 Dec 2026 – Mar 2027 (UG) · Slot A · Faculty: Sudhagar D

© 2026 Vino Aldrin E. This is my own coursework repository. Please do not copy or submit it as your own work.

## Assignment I (CO1) – Secure Patient-Record Exchange for a Multi-Hospital Healthcare Network

**Complete assignment, all 12 tasks in one document:** [ASSIGNMENT 1 (CO1) - ALL TASKS](ASSIGNMENT%201%20%28CO1%29%20-%20ALL%20TASKS)

Earlier parts, by session:

| Session | Folder | Tasks | Contents |
|---|---|---|---|
| Session 1 | `SESSION 1/Assignment I` | Task 1, Task 2 | Threats, attacks and risk evaluation (risk table, priority order) · Security goals mapping and gaps of classical ciphers |
| Session 2 | `SESSION 2/Assignment I` | Task 3 | Bell-LaPadula model – levels and compartments, 17 worked access decisions, critique (emergency, billing write-down, tranquility, trusted subjects), verdict |
| Session 3 | `SESSION 3/Assignment I` | Task 4, Task 5 | Four cipher schemes (monoalphabetic, Vigenère, Hill 3 × 3, columnar transposition) with algorithms and worked examples · Key spaces, a Hill inverse by hand, modular functions, key space versus real security · programs in `code` |
| Session 4 | `SESSION 4/Assignment I` | Task 5, Task 6 | Key spaces, Hill inverse, modular functions · five worked attacks (brute force, letter frequency, Kasiski and IC, known plaintext on Hill, digrams), every attack on every scheme, ranking by resistance · programs in `code` |

## Session work

| Session | Before class | In class |
|---|---|---|
| Session 1 (21-12-2026) | [Caesar cipher in C](SESSION%201/Before%20Class/Caesar-Cipher-C-Program.pdf) ([caesar.c](SESSION%201/Before%20Class/caesar.c)) · [Network security, passive and active attacks](SESSION%201/Before%20Class/Network-Security.pdf) | [Discussion: types of security attacks](SESSION%201/In%20Class/Discussion-Security-Attacks.pdf) |
| Session 2 (21-12-2026) | [Monoalphabetic cipher in C](SESSION%202/Before%20Class/Monoalphabetic-Cipher-C-Program.pdf) ([mono.c](SESSION%202/Before%20Class/mono.c)) · [Threats, risks and the CIA triad](SESSION%202/Before%20Class/Threats-Risks-CIA-Triad.pdf) | [Role-based learning: AIIMS breach](SESSION%202/In%20Class/Role-based-Learning-AIIMS-Breach.pdf) |
| Session 3 (23-12-2026) | [Playfair cipher in C](SESSION%203/Before%20Class/Playfair-Cipher-C-Program.pdf) ([playfair.c](SESSION%203/Before%20Class/playfair.c)) · [Classical cryptography](SESSION%203/Before%20Class/Classical-Cryptography.pdf) | [Role-based learning: Caesar, monoalphabetic and Vigenère](SESSION%203/In%20Class/Role-based-Learning-Classical-Ciphers.pdf) |
| Session 4 (23-12-2026) | [Polyalphabetic cipher in C](SESSION%204/Before%20Class/Polyalphabetic-Cipher-C-Program.pdf) ([vigenere.c](SESSION%204/Before%20Class/vigenere.c)) · [Playfair and Hill cipher](SESSION%204/Before%20Class/Playfair-and-Hill-Cipher.pdf) | [Discussion: Playfair and Hill problems](SESSION%204/In%20Class/Discussion-Playfair-and-Hill.pdf) |
| Session 5 (28-12-2026) | [Affine Caesar cipher in C](SESSION%205/Before%20Class/Affine-Caesar-Cipher-C-Program.pdf) ([affine.c](SESSION%205/Before%20Class/affine.c)) · [Transposition and steganography](SESSION%205/Before%20Class/Transposition-and-Steganography.pdf) | [Discussion: transposition and steganography](SESSION%205/In%20Class/Discussion-Transposition-and-Steganography.pdf) ([stego.py](SESSION%205/In%20Class/stego.py)) |
| Session 6 (28-12-2026) | [Breaking an affine cipher in C](SESSION%206/Before%20Class/Breaking-Affine-Cipher-C-Program.pdf) ([breakaffine.c](SESSION%206/Before%20Class/breakaffine.c)) · [Euclidean Algorithm](SESSION%206/Before%20Class/Euclidean-Algorithm.pdf) ([gcd.c](SESSION%206/Before%20Class/gcd.c)) | [Discussion: GCD problems](SESSION%206/In%20Class/Discussion-GCD-Problems.pdf) |
| Session 7 (30-12-2026) | [Decrypting a simple substitution cipher in C](SESSION%207/Before%20Class/Simple-Substitution-Decryption-C-Program.pdf) ([substitution.c](SESSION%207/Before%20Class/substitution.c)) · [Modular arithmetic and modular inverse](SESSION%207/Before%20Class/Modular-Arithmetic.pdf) ([modular.c](SESSION%207/Before%20Class/modular.c)) | [Discussion: modular arithmetic and modular inverse](SESSION%207/In%20Class/Discussion-Modular-Arithmetic.pdf) |
| Session 8 (30-12-2026) | [Keyword cipher in C](SESSION%208/Before%20Class/Keyword-Cipher-C-Program.pdf) ([keyword.c](SESSION%208/Before%20Class/keyword.c)) · [Extended Euclidean Algorithm and Fermat](SESSION%208/Before%20Class/Extended-Euclid-and-Fermat.pdf) ([egcd.c](SESSION%208/Before%20Class/egcd.c)) | [Discussion: Extended Euclid, inverse and Fermat](SESSION%208/In%20Class/Discussion-Extended-Euclid-and-Fermat.pdf) |
| Session 9 (04-01-2027) | [Euler phi-function and Euler theorem](SESSION%209/Before%20Class/Euler-Phi-and-Euler-Theorem.pdf) ([phi.c](SESSION%209/Before%20Class/phi.c)) · [Playfair decryption, PT-109](SESSION%209/Before%20Class/Playfair-PT-109-C-Program.pdf) ([pt109.c](SESSION%209/Before%20Class/pt109.c)) | |

## Lab programs

Programs 1 to 10 in C and Python with output: [LAB PROGRAMS](LAB%20PROGRAMS)

## C programs

The screenshots show the programs compiled with gcc and run in a Linux terminal.

| Session | Folder | Program | File | Output |
|---|---|---|---|---|
| 1 | Before Class | Caesar cipher | [caesar.c](SESSION%201/Before%20Class/caesar.c) | [screenshot](SESSION%201/Before%20Class/caesar-output.png) |
| 2 | Before Class | Monoalphabetic cipher | [mono.c](SESSION%202/Before%20Class/mono.c) | [screenshot](SESSION%202/Before%20Class/mono-output.png) |
| 3 | Before Class | Playfair cipher | [playfair.c](SESSION%203/Before%20Class/playfair.c) | [screenshot](SESSION%203/Before%20Class/playfair-output.png) |
| 3 | In Class | Caesar cipher | [caesar.c](SESSION%203/In%20Class/caesar.c) | [screenshot](SESSION%203/In%20Class/caesar-output.png) |
| 3 | In Class | Monoalphabetic cipher | [mono.c](SESSION%203/In%20Class/mono.c) | [screenshot](SESSION%203/In%20Class/mono-output.png) |
| 3 | In Class | Vigenère cipher | [vigenere.c](SESSION%203/In%20Class/vigenere.c) | [screenshot](SESSION%203/In%20Class/vigenere-output.png) |
| 3 | Assignment I | Four ciphers, worked examples (needs ciphers.h) | [check_ciphers.c](SESSION%203/Assignment%20I/code/check_ciphers.c) | [screenshot](SESSION%203/Assignment%20I/code/check_ciphers-output.png) |
| 3 | Assignment I | Index of coincidence (needs ciphers.h) | [ic.c](SESSION%203/Assignment%20I/code/ic.c) | [screenshot](SESSION%203/Assignment%20I/code/ic-output.png) |
| 3 | Assignment I | Breaking a monoalphabetic cipher | [break_mono.c](SESSION%203/Assignment%20I/code/break_mono.c) | [screenshot](SESSION%203/Assignment%20I/code/break_mono-output.png) |
| 4 | Before Class | Polyalphabetic (Vigenère) cipher | [vigenere.c](SESSION%204/Before%20Class/vigenere.c) | [screenshot](SESSION%204/Before%20Class/vigenere-output.png) |
| 4 | Before Class | Playfair cipher | [playfair.c](SESSION%204/Before%20Class/playfair.c) | [screenshot](SESSION%204/Before%20Class/playfair-output.png) |
| 4 | Before Class | Hill cipher | [hill.c](SESSION%204/Before%20Class/hill.c) | [screenshot](SESSION%204/Before%20Class/hill-output.png) |
| 4 | In Class | Playfair cipher | [playfair.c](SESSION%204/In%20Class/playfair.c) | [screenshot](SESSION%204/In%20Class/playfair-output.png) |
| 4 | In Class | Hill cipher | [hill.c](SESSION%204/In%20Class/hill.c) | [screenshot](SESSION%204/In%20Class/hill-output.png) |
| 4 | Assignment I | Four ciphers, worked examples (needs ciphers.h) | [check_ciphers.c](SESSION%204/Assignment%20I/code/check_ciphers.c) | [screenshot](SESSION%204/Assignment%20I/code/check_ciphers-output.png) |
| 4 | Assignment I | Five attacks on the ciphers (needs ciphers.h) | [attacks.c](SESSION%204/Assignment%20I/code/attacks.c) | [screenshot](SESSION%204/Assignment%20I/code/attacks-output.png) |
| 5 | Before Class | Affine Caesar cipher | [affine.c](SESSION%205/Before%20Class/affine.c) | [screenshot](SESSION%205/Before%20Class/affine-output.png) |
| 5 | Before Class | Rail Fence cipher | [railfence.c](SESSION%205/Before%20Class/railfence.c) | [screenshot](SESSION%205/Before%20Class/railfence-output.png) |
| 5 | Before Class | Columnar Transposition | [columnar.c](SESSION%205/Before%20Class/columnar.c) | [screenshot](SESSION%205/Before%20Class/columnar-output.png) |
| 5 | In Class | Rail Fence cipher | [railfence.c](SESSION%205/In%20Class/railfence.c) | [screenshot](SESSION%205/In%20Class/railfence-output.png) |
| 5 | In Class | Columnar Transposition | [columnar.c](SESSION%205/In%20Class/columnar.c) | [screenshot](SESSION%205/In%20Class/columnar-output.png) |
| 5 | In Class | Hiding a message in a BMP image | [stego.c](SESSION%205/In%20Class/stego.c) | [screenshot](SESSION%205/In%20Class/stego-output.png) |
| 6 | Before Class | Breaking an affine cipher | [breakaffine.c](SESSION%206/Before%20Class/breakaffine.c) | [screenshot](SESSION%206/Before%20Class/breakaffine-output.png) |
| 6 | Before Class | Euclidean Algorithm | [gcd.c](SESSION%206/Before%20Class/gcd.c) | [screenshot](SESSION%206/Before%20Class/gcd-output.png) |
| 6 | In Class | Euclidean Algorithm | [gcd.c](SESSION%206/In%20Class/gcd.c) | [screenshot](SESSION%206/In%20Class/gcd-output.png) |
| 7 | Before Class | Decrypting a simple substitution cipher | [substitution.c](SESSION%207/Before%20Class/substitution.c) | [screenshot](SESSION%207/Before%20Class/substitution-output.png) |
| 7 | Before Class | Modular arithmetic and inverse | [modular.c](SESSION%207/Before%20Class/modular.c) | [screenshot](SESSION%207/Before%20Class/modular-output.png) |
| 8 | Before Class | Keyword cipher | [keyword.c](SESSION%208/Before%20Class/keyword.c) | [screenshot](SESSION%208/Before%20Class/keyword-output.png) |
| 8 | Before Class | Extended Euclid and Fermat | [egcd.c](SESSION%208/Before%20Class/egcd.c) | [screenshot](SESSION%208/Before%20Class/egcd-output.png) |

## Quiz scores (after class)

| Session | Topic | Score |
|---|---|---|
| Session 1 | Network security, passive and active attacks | 5/5 (100%) |
| Session 2 | Security threats, risks and the CIA triad | 5/5 (100%) |
| Session 3 | Caesar, monoalphabetic and Vigenère ciphers | 5/5 (100%) |
| Session 4 | Playfair and Hill ciphers | 5/5 (100%) |
