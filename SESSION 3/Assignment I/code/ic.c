/* CSA5105 Assignment I, section 5.4: index of coincidence of each scheme
   Vino Aldrin E, 192511481
   gcc -o ic ic.c */
#include "ciphers.h"
void show(const char *name, const char *s) {
    int count[26] = {0};
    for (int i = 0; s[i]; i++) count[s[i] - 'A']++;
    printf("%-15sIC = %.4f   most common:", name, ic(s, 1));
    for (int k = 0; k < 5; k++) {
        int top = 0;
        for (int i = 1; i < 26; i++) if (count[i] > count[top]) top = i;
        printf(" %c%d", 'A' + top, count[top]);
        count[top] = 0;
    }
    printf("\n");
}
int main() {
    static char note[MAX], c[MAX];
    char t[27];
    int k[3][3];
    printf("Letters in the note: %d\n", readNote("note.txt", note));
    show("Plaintext", note);
    makeTable("PHARMACY", t);
    mono(note, t, c); show("Monoalphabetic", c);
    vig(note, "MEDICS", 1, c); show("Vigenere", c);
    hillKey("HOSPITALS", k);
    hill(note, k, c); show("Hill 3x3", c);
    columnar(note, "TRIAGE", 0, c); show("Columnar", c);
    return 0;
}
