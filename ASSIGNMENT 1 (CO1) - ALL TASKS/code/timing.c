/* Vino Aldrin E, 192511481
   CSA5105 Assignment 1, Task 9 and 10: the same text through six ciphers, decrypt(encrypt(m)) = m and time */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define N 47
const char AL[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 .,:-/()%+#";
const char *NOTE = "PATIENT ID PT-20481. DIAGNOSIS: TYPE TWO DIABETES. THE PATIENT REPORTS THIRST AND BLURRED VISION. GLUCOSE 214 (CLINIC 7). PRESCRIPTION: METFORMIN 500MG, 2/DAY + LOSARTAN 50MG AT NIGHT FOR 30 DAYS. CHECK THE FEET FOR CUTS EACH DAY. ";
int num[256], table[N], back[N], KI[3][3];
int V[6] = {12, 4, 3, 8, 2, 18}, K[3][3] = {{7, 14, 18}, {15, 8, 19}, {0, 11, 18}}, order[6] = {3, 5, 4, 2, 1, 0};   /* MEDICS, HOSPITALS, TRIAGE */
void shift(const int *a, int *b, int n, const int *k, int m, int s) { for (int i = 0; i < n; i++) b[i] = (a[i] + s * k[i % m] + N) % N; }
void swap_table(const int *a, int *b, int n, const int *t) { for (int i = 0; i < n; i++) b[i] = t[a[i]]; }
void hill(const int *a, int *b, int n, int k[3][3]) {
    for (int i = 0; i < n; i += 3) for (int r = 0; r < 3; r++) b[i+r] = (k[r][0] * a[i] + k[r][1] * a[i+1] + k[r][2] * a[i+2]) % N;
}
void columns(const int *a, int *b, int n, int dec) {
    int p = 0;
    for (int c = 0; c < 6; c++) for (int i = order[c]; i < n; i += 6, p++) if (dec) b[i] = a[p]; else b[p] = a[i];
}
void inverse() {
    int d = 0, x = 1;
    for (int i = 0; i < 3; i++) d += K[0][i] * (K[1][(i+1)%3] * K[2][(i+2)%3] - K[1][(i+2)%3] * K[2][(i+1)%3]);
    d = (d % N + N) % N;
    while (d * x % N != 1) x++;
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) {
        int a = K[(j+1)%3][(i+1)%3] * K[(j+2)%3][(i+2)%3] - K[(j+1)%3][(i+2)%3] * K[(j+2)%3][(i+1)%3];
        KI[i][j] = ((a * x) % N + N) % N;
    }
}
void run(int w, const int *a, int *b, int n, int dec) {
    static int t[100020];
    int c[1] = {3}, s = dec ? -1 : 1;
    if (w == 0) shift(a, b, n, c, 1, s);
    if (w == 1) swap_table(a, b, n, dec ? back : table);
    if (w == 2) shift(a, b, n, V, 6, s);
    if (w == 3) hill(a, b, n, dec ? KI : K);
    if (w == 4) columns(a, b, n, dec);
    if (w == 5) { if (dec) { columns(a, t, n, 1); shift(t, b, n, V, 6, -1); } else { shift(a, t, n, V, 6, 1); columns(t, b, n, 0); } }
}
int main() {
    const char *name[] = {"Caesar", "Mono", "Vigenere", "Hill 3x3", "Columnar", "Two layers"};
    static int m[100020], c[100020], p[100020];
    int size[] = {100, 1000, 10000, 100000}, len = strlen(NOTE), good = 0;
    for (int i = 0; i < N; i++) num[(int)AL[i]] = i;
    for (int i = 0; i < N; i++) { table[i] = (i * 5 + 11) % N; back[table[i]] = i; }
    inverse();
    printf("Timing test - Vino Aldrin E, 192511481\nmicroseconds, encrypt / decrypt\n\n%-9s", "symbols");
    for (int w = 0; w < 6; w++) printf("%16s", name[w]);
    printf("\n");
    for (int k = 0; k < 4; k++) {
        int n = (size[k] + 5) / 6 * 6, rep = 20000000 / n / 10;
        for (int i = 0; i < n; i++) m[i] = i < size[k] ? num[(int)NOTE[i % len]] : N - 1;
        printf("%-9d", size[k]);
        for (int w = 0; w < 6; w++) {
            clock_t t = clock();
            for (int r = 0; r < rep; r++) run(w, m, c, n, 0);
            double e = 1e6 * (clock() - t) / CLOCKS_PER_SEC / rep;
            t = clock();
            for (int r = 0; r < rep; r++) run(w, c, p, n, 1);
            printf("%8.1f /%6.1f", e, 1e6 * (clock() - t) / CLOCKS_PER_SEC / rep);
            good += !memcmp(m, p, n * sizeof(int)) && memcmp(m, c, n * sizeof(int));
        }
        printf("\n");
    }
    printf("\ndecrypt(encrypt(m)) = m: %d of 24 tests correct\n", good);
    return 0;
}
