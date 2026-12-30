/* Playfair decryption of the PT-109 message
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <string.h>
#include <ctype.h>
char m[5][5];
int row[26], col[26];
void matrix(const char *key) {          /* key first, then the unused letters, I and J share a cell */
    char all[200];
    int used[26] = {0}, k = 0, i;
    strcpy(all, key);
    strcat(all, "ABCDEFGHIKLMNOPQRSTUVWXYZ");
    for (i = 0; all[i]; i++) {
        int c;
        if (!isalpha((unsigned char)all[i])) continue;
        c = toupper((unsigned char)all[i]) - 'A';
        if (c == 9) c = 8;
        if (used[c]) continue;
        used[c] = 1;
        m[k / 5][k % 5] = 'A' + c;
        row[c] = k / 5; col[c] = k % 5;
        k++;
    }
    row[9] = row[8]; col[9] = col[8];
}
int main() {
    char key[100], line[400], ct[400];
    int n = 0, i, j;
    printf("Enter the key: ");
    if (!fgets(key, sizeof key, stdin)) return 1;
    printf("Enter the ciphertext: ");
    if (!fgets(line, sizeof line, stdin)) return 1;
    for (i = 0; line[i]; i++) if (isalpha((unsigned char)line[i])) ct[n++] = toupper((unsigned char)line[i]);
    matrix(key);
    printf("\nPlayfair matrix\n");
    for (i = 0; i < 5; i++) { for (j = 0; j < 5; j++) printf(" %c", m[i][j]); printf("\n"); }
    printf("\n%d letters, %d pairs\nPlaintext:\n", n, n / 2);
    for (i = 0; i + 1 < n; i += 2) {
        int a = ct[i] - 'A', b = ct[i+1] - 'A', r1 = row[a], c1 = col[a], r2 = row[b], c2 = col[b];
        if (r1 == r2 && c1 == c2) printf("%c%c", ct[i], ct[i+1]);           /* same letter twice: copy */
        else if (r1 == r2) printf("%c%c", m[r1][(c1+4)%5], m[r2][(c2+4)%5]);  /* same row: left */
        else if (c1 == c2) printf("%c%c", m[(r1+4)%5][c1], m[(r2+4)%5][c2]);  /* same column: up */
        else printf("%c%c", m[r1][c2], m[r2][c1]);                            /* rectangle */
        if ((i / 2 + 1) % 25 == 0) printf("\n");
    }
    printf("\n");
    return 0;
}
