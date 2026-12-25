/* Caesar cipher, key k from 1 to 25
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <string.h>
#include <ctype.h>
void caesar(char *in, int k, char *out) {
    int i;
    for (i = 0; in[i]; i++) {
        if (isupper((unsigned char)in[i])) out[i] = (in[i] - 'A' + k) % 26 + 'A';
        else if (islower((unsigned char)in[i])) out[i] = (in[i] - 'a' + k) % 26 + 'a';
        else out[i] = in[i];                /* spaces, digits and symbols stay the same */
    }
    out[i] = 0;
}
int main() {
    char plain[200], enc[200], dec[200];
    int k;
    printf("Enter the plaintext: ");
    if (!fgets(plain, sizeof plain, stdin)) return 1;
    plain[strcspn(plain, "\n")] = 0;
    printf("Enter the key k (1 to 25): ");
    if (scanf("%d", &k) != 1 || k < 1 || k > 25) {
        printf("Invalid key, k must be between 1 and 25\n");
        return 1;
    }
    caesar(plain, k, enc);
    caesar(enc, 26 - k, dec);               /* 26 - k more places brings every letter back */
    printf("\nCiphertext: %s\nDecrypted:  %s\n", enc, dec);
    printf("\nThe same text with every key:\n");
    for (int s = 1; s <= 25; s++) {
        caesar(plain, s, enc);
        printf("k = %2d  %s\n", s, enc);
    }
    return 0;
}
