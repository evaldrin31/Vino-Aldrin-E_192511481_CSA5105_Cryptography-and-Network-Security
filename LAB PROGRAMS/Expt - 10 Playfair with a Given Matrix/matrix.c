/* Playfair cipher with the matrix given in the question
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <string.h>
#include <ctype.h>
const char *m = "MFHIKUNOPQZVWXYELARGDSTBC";     /* I and J share one cell */
void playfair(const char *in, char *out, int d) {   /* d = 1 to encrypt, 4 to decrypt */
    int i;
    for (i = 0; in[i]; i += 2) {
        int a = strchr(m, in[i]) - m, b = strchr(m, in[i+1]) - m;
        if (a / 5 == b / 5) {
            out[i] = m[a/5*5 + (a+d) % 5];
            out[i+1] = m[b/5*5 + (b+d) % 5];
        } else if (a % 5 == b % 5) {
            out[i] = m[(a + 5*d) % 25];
            out[i+1] = m[(b + 5*d) % 25];
        } else {
            out[i] = m[a/5*5 + b%5];
            out[i+1] = m[b/5*5 + a%5];
        }
    }
    out[i] = 0;
}
void show(const char *name, const char *s) {
    printf("%s", name);
    for (int i = 0; s[i]; i += 2) printf("%c%c ", s[i], s[i+1]);
    printf("\n");
}
int main() {
    const char *text = "Must see you over Cadogan West. Coming at once.";
    char t[100], p[200], c[200], d[200];
    int n = 0, k = 0;
    printf("Key matrix:\n");
    for (int i = 0; i < 25; i++) printf(" %c%s", m[i], i % 5 == 4 ? "\n" : "");
    printf("\nMessage: %s\n", text);
    for (int i = 0; text[i]; i++)
        if (isalpha((unsigned char)text[i])) t[n++] = toupper((unsigned char)text[i]) == 'J' ? 'I' : toupper((unsigned char)text[i]);
    for (int i = 0; i < n; i++) {        /* pairs, X between equal letters or at the end */
        p[k++] = t[i];
        if (i + 1 < n && t[i+1] != t[i]) p[k++] = t[++i];
        else p[k++] = 'X';
    }
    p[k] = 0;
    playfair(p, c, 1);
    playfair(c, d, 4);
    show("\nPairs:      ", p);
    show("Ciphertext: ", c);
    show("Decrypted:  ", d);
    return 0;
}
