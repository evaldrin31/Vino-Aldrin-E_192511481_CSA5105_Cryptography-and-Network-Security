/* Affine Caesar cipher, C = (a*p + b) mod 26
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <string.h>
#include <ctype.h>
int gcd(int x, int y) { return y ? gcd(y, x % y) : x; }
void affine(char *in, int m, int c, char *out) {
    int i;
    for (i = 0; in[i]; i++) {
        char base = isupper((unsigned char)in[i]) ? 'A' : 'a';
        if (isalpha((unsigned char)in[i])) out[i] = (m * (in[i] - base) + c) % 26 + base;
        else out[i] = in[i];
    }
    out[i] = 0;
}
int main() {
    char plain[200], enc[200], dec[200];
    int a, b, inv = 1;
    printf("Enter the plaintext: ");
    if (!fgets(plain, sizeof plain, stdin)) return 1;
    plain[strcspn(plain, "\n")] = 0;
    printf("Enter a: ");
    if (scanf("%d", &a) != 1) return 1;
    printf("Enter b: ");
    if (scanf("%d", &b) != 1) return 1;
    a = (a % 26 + 26) % 26;
    b = (b % 26 + 26) % 26;
    if (gcd(a, 26) != 1) {
        int d = 26 / gcd(a, 26);            /* p and p + d get the same letter */
        printf("\na = %d is not allowed, gcd(a, 26) = %d\n", a, gcd(a, 26));
        printf("E(0) = %d and E(%d) = %d, so it is not one-to-one\n", b, d % 26, (a * d + b) % 26);
        printf("(a) Limits on b: none, every b from 0 to 25 works\n(b) Values of a not allowed:");
        for (int i = 0; i < 26; i++) if (gcd(i, 26) != 1) printf(" %d", i);
        printf("\n");
        return 1;
    }
    while (a * inv % 26 != 1) inv++;        /* inverse of a modulo 26 */
    affine(plain, a, b, enc);
    affine(enc, inv, inv * (26 - b) % 26, dec);  /* p = inv*(C - b) */
    printf("\nInverse of a: %d\nCiphertext: %s\nDecrypted:  %s\n", inv, enc, dec);
    return 0;
}
