# Assignment I (CO1) – Task 5 and Task 6

**Vino Aldrin E** · Reg. No. 192511481 · CSA5105, Slot A

| File | What it is |
|---|---|
| `Vino Aldrin E 192511481 CSA5105 Assignment I Task 5 and 6.pdf` | The report |
| `code/ciphers.h`, `code/check_ciphers.c` | C program: the ciphers, worked examples, Hill inverse and key counts (section 5.5) |
| `code/attacks.c` | C program: the five attacks, every attack on every cipher, and known plaintext on Hill (section 6.7). The letter frequency attack uses random swaps, so its values on the wrong ciphers differ a little from the report |
| `code/ciphers.py` | The ciphers: Caesar, monoalphabetic, Vigenère, Hill, columnar |
| `code/attacks.py` | The attacks: brute force, letter frequency, Kasiski and index of coincidence, known plaintext and row by row on Hill, digrams |
| `code/task6.py`, `code/output_task6.txt` | Every attack on every scheme and the success rate against text length (sections 6.7 and 6.8) |
| `code/longer_keys.py`, `code/output_longer_keys.txt` | The effect of a longer key (section 6.9) |
| `code/check_ciphers.py` | Worked examples, Hill inverse and key counts (section 5.5) |
| `code/data` | Invented clinic notes made by `make_data.py` (no real patients), and `quad.bin`, a table of four-letter groups made from the [wordfreq](https://pypi.org/project/wordfreq/) word list (data CC BY-SA 4.0) |

## How to run

```
cd code
gcc -o check_ciphers check_ciphers.c && ./check_ciphers
gcc -O2 -o attacks attacks.c -lm && ./attacks
python3 check_ciphers.py
python3 task6.py fast        # a few seconds
python3 task6.py             # full test, a few minutes
python3 longer_keys.py       # needs numpy
```
