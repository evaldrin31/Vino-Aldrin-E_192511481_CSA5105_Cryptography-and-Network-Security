# Assignment 1 (CO1) – Secure Patient-Record Exchange for a Multi-Hospital Healthcare Network

**Vino Aldrin E** · Reg. No. 192511481 · CSA5105, Slot A · SIMATS School of Engineering, Chennai

The report with all 12 tasks and the design challenge: [Vino Aldrin E 192511481 CSA5105 Assignment 1.pdf](Vino%20Aldrin%20E%20192511481%20CSA5105%20Assignment%201.pdf)

## Programs

| File in `code` | What it does | Task |
|---|---|---|
| `ciphers.py` | Caesar, monoalphabetic, Vigenère, Hill, columnar and Vigenère + columnar, for 26 letters or 47 symbols | 4 to 12 |
| `attacks.py` | Brute force, letter frequency, Kasiski and IC, known plaintext and row by row on Hill, digrams | 6, 7, 10 |
| `risk.py` | Ranks the attacks again with ratings moved by one step, 20,000 times | 1, 12 |
| `malleable.py` | Changes a dose in the ciphertext without the key | 2 |
| `blp.py` | Bell-LaPadula monitor, all 144 possible requests, forbidden flows | 3 |
| `tasks 5 and 6` | Worked examples, Hill inverse, key counts, every attack on every scheme | 4, 5, 6 |
| `product.py`, `product.c` | Vigenère + columnar against single attacks and the joint attack | 7 |
| `stego.py`, `task8.py`, `textstego.py` | Hiding in a scan and in a text, PSNR, chi-square, JPEG | 8 |
| `test_all.py`, `planted_mistakes.py` | 8,875 correctness tests, and 11 planted mistakes that they must find | 9 |
| `timing.c`, `evidence.py` | Encryption and decryption time, histograms, IC, attacks on long notes | 10 |
| `hill36.py`, `labtable.py`, `imagecipher.py` | Hill mod 36, lab table with checksum, scan encryption | Design challenge |
| `insider.py`, `insider.c` | The insider attack, and the new design under the same test | 12 |
| `make_data.py`, `make_scan.py` | Make the test texts and the test scan | all |

The files `output_*.txt` are the results used in the report. The folder `img` holds the encrypted scans.

## How to run

```
cd code
pip install numpy pillow
python3 test_all.py
python3 planted_mistakes.py
python3 insider.py
gcc timing.c -o timing && ./timing
gcc product.c -lm -o product && ./product
gcc insider.c -o insider && ./insider
```

The three C files and `blp.py`, `hill36.py` also run in an online compiler as single files.

## Screenshots (OnlineGDB)

| Task | Output |
|---|---|
| 2 · Changed dose | ![](screenshots/Task%202%20-%20Changed%20dose.png) |
| 3 · Bell-LaPadula monitor | ![](screenshots/Task%203%20-%20Bell-LaPadula%20monitor.png) |
| 7 · Joint attack | ![](screenshots/Task%207%20-%20Joint%20attack.png) |
| 9 · Timing test | ![](screenshots/Task%209%20-%20Timing%20test.png) |
| 12 · Insider attack | ![](screenshots/Task%2012%20-%20Insider%20attack.png) |
| Challenge · Hill mod 36 | ![](screenshots/Challenge%20-%20Hill%20mod%2036.png) |
| Challenge · Lab table | ![](screenshots/Challenge%20-%20Lab%20table.png) |

All patients, IDs and notes are invented. The scan is a slice of the MNI152 average brain (Montreal Neurological Institute, McGill University) with a simulated lesion. `quad.bin` is a table of four-letter groups made from the [wordfreq](https://pypi.org/project/wordfreq/) word list (CC BY-SA 4.0).
