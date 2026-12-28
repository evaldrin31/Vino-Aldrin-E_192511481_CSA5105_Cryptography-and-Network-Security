/* Columnar Transposition with a key word, empty cells take the key letter of their column
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <string.h>
#include <ctype.h>
int main() {
    char text[202], key[21], p[230], c[230], d[230];
    int order[20], m, n = 0, rows, j = 0, len;
    printf("Enter the plaintext: ");
    if (scanf(" %199[^\n]", text) != 1) return 1;
    printf("Enter the key word: ");
    if (scanf("%20s", key) != 1) return 1;
    m = strlen(key);
    for (int i = 0; i < m; i++) { key[i] = toupper((unsigned char)key[i]); order[i] = i; }
    for (int i = 0; text[i]; i++)
        if (isalpha((unsigned char)text[i])) p[n++] = toupper((unsigned char)text[i]);
    len = n;
    while (n % m) { p[n] = key[n % m]; n++; }
    p[n] = c[n] = d[n] = 0;
    rows = n / m;
    for (int i = 1; i < m; i++)   /* sort the columns by key letter */
        for (int q = i; q > 0 && key[order[q]] < key[order[q-1]]; q--) {
            int t = order[q]; order[q] = order[q-1]; order[q-1] = t;
        }
    for (int i = 0; i < m; i++) printf("%c ", key[i]);
    printf("\n");
    for (int i = 0; i < n; i++) printf("%c%c", p[i], (i + 1) % m ? ' ' : '\n');
    for (int i = 0; i < m; i++)
        for (int r = 0; r < rows; r++) c[j++] = p[r * m + order[i]];
    printf("Ciphertext: %s\n", c);
    j = 0;
    for (int i = 0; i < m; i++)
        for (int r = 0; r < rows; r++) d[r * m + order[i]] = c[j++];
    d[len] = 0;   /* remove the filling letters */
    printf("Decrypted: %s\n", d);
    return 0;
}
