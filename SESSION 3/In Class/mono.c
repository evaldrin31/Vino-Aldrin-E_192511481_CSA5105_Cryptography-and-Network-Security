/* Monoalphabetic substitution cipher
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <string.h>
#include <ctype.h>
int validKey(char *key) {                   /* 26 letters, each one exactly once */
    int seen[26] = {0};
    if (strlen(key) != 26) return 0;
    for (int i = 0; i < 26; i++) {
        if (!isalpha((unsigned char)key[i])) return 0;
        key[i] = toupper((unsigned char)key[i]);
        if (seen[key[i] - 'A']++) return 0;
    }
    return 1;
}
void substitute(char *in, char *map, char *out) {   /* map[0] replaces A, map[1] replaces B ... */
    int i;
    for (i = 0; in[i]; i++) {
        if (isupper((unsigned char)in[i])) out[i] = map[in[i] - 'A'];
        else if (islower((unsigned char)in[i])) out[i] = tolower(map[in[i] - 'a']);
        else out[i] = in[i];
    }
    out[i] = 0;
}
int main() {
    char key[64], back[27] = "", text[200], enc[200], dec[200];
    printf("Enter the cipher alphabet (26 letters): ");
    if (scanf("%63s", key) != 1) return 1;
    getchar();
    if (!validKey(key)) {
        printf("Invalid key, every letter from A to Z is needed exactly once\n");
        return 1;
    }
    for (int i = 0; i < 26; i++) back[key[i] - 'A'] = 'A' + i;    /* reverse mapping for decryption */
    printf("Enter the plaintext: ");
    if (!fgets(text, sizeof text, stdin)) return 1;
    text[strcspn(text, "\n")] = 0;
    substitute(text, key, enc);
    substitute(enc, back, dec);
    printf("\nPlain:  ABCDEFGHIJKLMNOPQRSTUVWXYZ\nCipher: %s\n", key);
    printf("\nPlaintext:  %s\nCiphertext: %s\nDecrypted:  %s\n", text, enc, dec);
    return 0;
}
