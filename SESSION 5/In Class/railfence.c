/* Rail Fence cipher, encryption and decryption
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <ctype.h>
int main() {
    char text[202], p[202], c[202], d[202];
    int rail[202], r, n = 0, k = 0, step = 1, j = 0;
    printf("Enter the plaintext: ");
    if (scanf(" %199[^\n]", text) != 1) return 1;
    printf("Enter the number of rails: ");
    if (scanf("%d", &r) != 1 || r < 2) { printf("Use 2 or more rails\n"); return 1; }
    for (int i = 0; text[i]; i++)
        if (isalpha((unsigned char)text[i])) p[n++] = toupper((unsigned char)text[i]);
    p[n] = c[n] = d[n] = 0;
    for (int i = 0; i < n; i++) {   /* zigzag: which rail each letter is on */
        rail[i] = k;
        if (k == 0) step = 1;
        else if (k == r - 1) step = -1;
        k += step;
    }
    for (int q = 0; q < r && q < n; q++) {
        printf("Rail %d: ", q + 1);
        for (int i = 0; i < n; i++)
            if (rail[i] == q) { putchar(p[i]); c[j++] = p[i]; }
        printf("\n");
    }
    printf("Ciphertext: %s\n", c);
    j = 0;
    for (int q = 0; q < r; q++)
        for (int i = 0; i < n; i++) if (rail[i] == q) d[i] = c[j++];
    printf("Decrypted: %s\n", d);
    return 0;
}
