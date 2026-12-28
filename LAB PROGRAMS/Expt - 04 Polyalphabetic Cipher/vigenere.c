/* Polyalphabetic substitution cipher (Vigenere)
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <string.h>
#include <ctype.h>
int cleanKey(char *k) {                 /* keep only the letters, in capitals */
    int n = 0;
    for (int i = 0; k[i]; i++)
        if (isalpha((unsigned char)k[i])) k[n++] = toupper((unsigned char)k[i]);
    k[n] = 0;
    return n;
}
void cipher(char *in, char *out, char *key, int n, int sign) {   /* sign = 1 encrypt, -1 decrypt */
    int i, j = 0;
    for (i = 0; in[i]; i++) {
        if (isalpha((unsigned char)in[i])) {
            int base = isupper((unsigned char)in[i]) ? 'A' : 'a';
            int shift = key[j % n] - 'A';               /* the alphabet used for this letter */
            out[i] = base + (in[i] - base + sign * shift + 26) % 26;
            j++;                                        /* spaces do not use up a key letter */
        } else out[i] = in[i];
    }
    out[i] = 0;
}
int main() {
    char text[200], key[100], enc[200], dec[200];
    printf("Enter the plaintext: ");
    if (!fgets(text, sizeof text, stdin)) return 1;
    text[strcspn(text, "\n")] = 0;
    printf("Enter the key: ");
    if (!fgets(key, sizeof key, stdin)) return 1;
    int n = cleanKey(key);
    if (n == 0) {
        printf("The key must have at least one letter\n");
        return 1;
    }
    printf("\nOne alphabet for each key letter:\n");
    printf("plain  ABCDEFGHIJKLMNOPQRSTUVWXYZ\n");
    for (int i = 0; i < n; i++) {
        printf("key %c  ", key[i]);
        for (int j = 0; j < 26; j++) putchar('A' + (key[i] - 'A' + j) % 26);
        putchar('\n');
    }
    cipher(text, enc, key, n, 1);
    cipher(enc, dec, key, n, -1);
    printf("\nPlaintext:  %s\nCiphertext: %s\nDecrypted:  %s\n", text, enc, dec);
    return 0;
}
