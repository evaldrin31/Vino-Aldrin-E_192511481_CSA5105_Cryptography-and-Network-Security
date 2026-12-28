# Assignment I (CO1) – Task 4 and Task 5

**Vino Aldrin E** · Reg. No. 192511481 · CSA5105, Slot A

| File | What it is |
|---|---|
| `Vino Aldrin E 192511481 CSA5105 Assignment I Task 4 and 5.pdf` | The report |
| `code/check_ciphers.c`, `code/ciphers.h` | C program: the four worked examples, the Hill inverse and the key counts (section 5.5) |
| `code/ic.c` | C program: index of coincidence of each scheme (section 5.4) |
| `code/check_ciphers.py` | Checks the four worked examples, the Hill inverse and the key counts (section 5.5) |
| `code/break_mono.c`, `code/run_attack.py` | Attack on the monoalphabetic cipher and the index of coincidence values (section 5.4) |
| `code/note.txt` | Test note of 432 letters, invented for this assignment (not a real patient) |
| `code/quad.bin`, `code/make_quad.py` | Table of four-letter groups used by the attack, and the script that makes it from the [wordfreq](https://pypi.org/project/wordfreq/) word list (data CC BY-SA 4.0) |

## How to run

```
cd code
gcc -o check_ciphers check_ciphers.c && ./check_ciphers
gcc -o ic ic.c && ./ic
python3 check_ciphers.py
gcc -O2 -o break_mono break_mono.c
python3 run_attack.py
```
