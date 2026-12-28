/* Playfair cipher using a 5 x 5 key matrix
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <string.h>
#include <ctype.h>
char m[5][5];
int row[26], col[26];
void makeMatrix(char *key) {
    int used[26] = {0}, k = 0;
    char all[200];
    snprintf(all, sizeof all, "%.100sABCDEFGHIKLMNOPQRSTUVWXYZ", key);
    for (int i = 0; all[i]; i++) {
        if (!isalpha((unsigned char)all[i])) continue;
        int c = toupper((unsigned char)all[i]) - 'A';
        if (c == 'J' - 'A') c = 'I' - 'A';     /* I and J share one cell */
        if (used[c]) continue;
        used[c] = 1;
        m[k / 5][k % 5] = 'A' + c;
        row[c] = k / 5;
        col[c] = k % 5;
        k++;
    }
}
void prepare(char *in, char *out) {            /* make pairs, no pair may have equal letters */
    char t[200];
    int n = 0, k = 0;
    for (; *in; in++)
        if (isalpha((unsigned char)*in)) t[n++] = toupper((unsigned char)*in) == 'J' ? 'I' : toupper((unsigned char)*in);
    for (int i = 0; i < n; i++) {
        out[k++] = t[i];
        if (i + 1 < n && t[i + 1] != t[i]) out[k++] = t[++i];
        else out[k++] = t[i] == 'X' ? 'Q' : 'X';
    }
    out[k] = 0;
}
void playfair(char *in, char *out, int d) {    /* d = 1 to encrypt, 4 to decrypt */
    int i;
    for (i = 0; in[i]; i += 2) {
        int a = in[i] - 'A', b = in[i + 1] - 'A';
        if (row[a] == row[b]) {                /* same row: next letter in the row */
            out[i] = m[row[a]][(col[a] + d) % 5];
            out[i + 1] = m[row[b]][(col[b] + d) % 5];
        } else if (col[a] == col[b]) {         /* same column: next letter below */
            out[i] = m[(row[a] + d) % 5][col[a]];
            out[i + 1] = m[(row[b] + d) % 5][col[b]];
        } else {                               /* rectangle: swap the columns */
            out[i] = m[row[a]][col[b]];
            out[i + 1] = m[row[b]][col[a]];
        }
    }
    out[i] = 0;
}
void show(char *name, char *s) {
    printf("%-15s", name);
    for (int i = 0; s[i]; i += 2) printf("%c%c ", s[i], s[i + 1]);
    printf("\n");
}
int main() {
    char key[100], text[200], p[402], c[402], back[402];
    printf("Enter the keyword: ");
    if (!fgets(key, sizeof key, stdin)) return 1;
    printf("Enter the plaintext: ");
    if (!fgets(text, sizeof text, stdin)) return 1;
    makeMatrix(key);
    prepare(text, p);
    playfair(p, c, 1);
    playfair(c, back, 4);
    printf("\n5 x 5 key matrix:\n");
    for (int i = 0; i < 5; i++) {
        for (int j = 0; j < 5; j++) printf(" %c", m[i][j]);
        printf("\n");
    }
    printf("\n");
    show("Pairs:", p);
    show("Ciphertext:", c);
    show("Decrypted:", back);
    return 0;
}
