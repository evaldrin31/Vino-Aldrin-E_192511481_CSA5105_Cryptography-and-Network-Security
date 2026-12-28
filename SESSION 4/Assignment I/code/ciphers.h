/* CSA5105 Assignment I: the five ciphers for letters A to Z
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAX 20000
static int mod(int x) { return (x % 26 + 26) % 26; }
/* vigenere, sign 1 encrypts and -1 decrypts. caesar is the same with a key of one letter */
static void vig(const char *in, const char *key, int sign, char *out) {
    int n = strlen(in), m = strlen(key);
    for (int i = 0; i < n; i++) out[i] = 'A' + mod(in[i] - 'A' + sign * (key[i % m] - 'A'));
    out[n] = 0;
}
/* monoalphabetic: keyword first, then the letters that are left */
static void makeTable(const char *word, char *t) {
    char all[80];
    int used[26] = {0}, k = 0;
    snprintf(all, sizeof all, "%.50sABCDEFGHIJKLMNOPQRSTUVWXYZ", word);
    for (int i = 0; all[i]; i++) if (!used[all[i] - 'A']) { used[all[i] - 'A'] = 1; t[k++] = all[i]; }
    t[26] = 0;
}
static void mono(const char *in, const char *t, char *out) {
    int i;
    for (i = 0; in[i]; i++) out[i] = t[in[i] - 'A'];
    out[i] = 0;
}
static void monoBack(const char *in, const char *t, char *out) {
    int i;
    for (i = 0; in[i]; i++) out[i] = 'A' + (strchr(t, in[i]) - t);
    out[i] = 0;
}
/* hill 3 x 3, C = K x P mod 26 */
static int cof(int m[3][3], int i, int j) {
    int a = (i+1) % 3, b = (i+2) % 3, c = (j+1) % 3, d = (j+2) % 3;
    return m[a][c] * m[b][d] - m[a][d] * m[b][c];
}
static int det(int m[3][3]) { return m[0][0]*cof(m,0,0) + m[0][1]*cof(m,0,1) + m[0][2]*cof(m,0,2); }
static int inverse(int m[3][3], int out[3][3]) {   /* gives 0 if there is no inverse */
    int d = mod(det(m)), x;
    for (x = 1; x < 26; x++) if (d * x % 26 == 1) break;
    if (x == 26) return 0;
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) out[i][j] = mod(x * mod(cof(m, j, i)));
    return 1;
}
static void hillKey(const char *word, int k[3][3]) { for (int i = 0; i < 9; i++) k[i/3][i%3] = word[i] - 'A'; }
static void hill(const char *in, int k[3][3], char *out) {   /* length must be a multiple of 3 */
    int n = strlen(in);
    for (int i = 0; i < n; i++) {
        const char *p = in + i / 3 * 3;
        out[i] = 'A' + (k[i%3][0]*(p[0]-'A') + k[i%3][1]*(p[1]-'A') + k[i%3][2]*(p[2]-'A')) % 26;
    }
    out[n] = 0;
}
/* columnar: columns are read in alphabetical order of the key letters */
static void columnar(const char *in, const char *key, int back, char *out) {   /* length must be a multiple of the key */
    int n = strlen(in), m = strlen(key), r = n / m;
    for (int j = 0; j < m; j++) {
        int rank = 0;
        for (int q = 0; q < m; q++) if (key[q] < key[j] || (key[q] == key[j] && q < j)) rank++;
        for (int i = 0; i < r; i++) {
            if (back) out[i*m + j] = in[rank*r + i];
            else out[rank*r + i] = in[i*m + j];
        }
    }
    out[n] = 0;
}
/* index of coincidence */
static double ic(const char *s, int step) {   /* average over every step-th letter */
    double sum = 0;
    int n = strlen(s);
    for (int a = 0; a < step; a++) {
        int count[26] = {0}, len = 0;
        double x = 0;
        for (int i = a; i < n; i += step) { count[s[i] - 'A']++; len++; }
        for (int i = 0; i < 26; i++) x += count[i] * (count[i] - 1.0);
        sum += x / (len * (len - 1.0));
    }
    return sum / step;
}
static int readNote(const char *name, char *s) {   /* keeps only the letters */
    FILE *f = fopen(name, "r");
    int c, n = 0;
    if (!f) { printf("%s not found\n", name); exit(1); }
    while ((c = fgetc(f)) != EOF && n < MAX - 1) if (c >= 'A' && c <= 'Z') s[n++] = c;
    fclose(f);
    s[n] = 0;
    return n;
}
