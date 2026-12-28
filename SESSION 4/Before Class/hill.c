/* Hill cipher with a 2 x 2 key matrix, C = K x P mod 26
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <string.h>
#include <ctype.h>
void hill(int k[2][2], const char *in, char *out) {
    int i, n = strlen(in);
    for (i = 0; i < n; i += 2) {
        int a = in[i] - 'A', b = in[i+1] - 'A';
        out[i] = (k[0][0] * a + k[0][1] * b) % 26 + 'A';
        out[i+1] = (k[1][0] * a + k[1][1] * b) % 26 + 'A';
    }
    out[n] = 0;
}
int main() {
    char text[202], p[202], c[202], d[202];
    int k[2][2], inv[2][2], det, x, n = 0;
    printf("Enter the key matrix (4 numbers, row by row): ");
    if (scanf("%d %d %d %d", &k[0][0], &k[0][1], &k[1][0], &k[1][1]) != 4) return 1;
    for (int i = 0; i < 4; i++) k[i/2][i%2] = (k[i/2][i%2] % 26 + 26) % 26;
    printf("Enter the plaintext: ");
    if (scanf(" %199[^\n]", text) != 1) return 1;
    for (int i = 0; text[i]; i++)
        if (isalpha((unsigned char)text[i])) p[n++] = toupper((unsigned char)text[i]);
    if (n % 2) p[n++] = 'X';
    p[n] = 0;
    hill(k, p, c);
    printf("Ciphertext: %s\n", c);
    det = ((k[0][0] * k[1][1] - k[0][1] * k[1][0]) % 26 + 26) % 26;
    for (x = 1; x < 26; x++) if (det * x % 26 == 1) break;
    if (x == 26) {
        printf("det K = %d has no inverse mod 26, so this key cannot decrypt\n", det);
        return 0;
    }
    inv[0][0] = x * k[1][1] % 26;
    inv[0][1] = x * (26 - k[0][1]) % 26;
    inv[1][0] = x * (26 - k[1][0]) % 26;
    inv[1][1] = x * k[0][0] % 26;
    printf("det K = %d, inverse of det = %d\n", det, x);
    printf("Inverse matrix: %d %d / %d %d\n", inv[0][0], inv[0][1], inv[1][0], inv[1][1]);
    hill(inv, c, d);
    printf("Decrypted: %s\n", d);
    return 0;
}
