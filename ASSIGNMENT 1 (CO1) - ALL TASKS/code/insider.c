/* Vino Aldrin E, 192511481
   CSA5105 Assignment 1, Task 12: the insider opens Vigenere (12 symbols) + columnar (9 columns) from three copied messages
   he only knows that every message starts with PATIENT ID PT- */
#include <stdio.h>
#include <string.h>
#include <time.h>
#define N 47
const char AL[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 .,:-/()%+#", HEAD[] = "PATIENT ID PT-";
const char *MSG[3] = {"PATIENT ID PT-20481. DIAGNOSIS: TYPE TWO DIABETES. PRESCRIPTION: METFORMIN 500MG, 2/DAY.",
    "PATIENT ID PT-77310. DIAGNOSIS: UNSTABLE ANGINA. PRESCRIPTION: ATORVASTATIN 10MG AT NIGHT.",
    "PATIENT ID PT-51906. DIAGNOSIS: DENGUE FEVER. PRESCRIPTION: PARACETAMOL 650MG, 3/DAY."};
const char SECRET[] = "4R(7K+JYAX4Q";
int ORDER[9] = {6, 8, 3, 5, 0, 7, 4, 2, 1};   /* columns in the order of reading */
int at(char x) { return strchr(AL, x) - AL; }
void encrypt(const char *m, char *c) {
    char t[200];
    int n = strlen(m), p = 0;
    strcpy(t, m);
    while (n % 9) t[n++] = '#';
    for (int i = 0; i < n; i++) t[i] = AL[(at(t[i]) + at(SECRET[i % 12])) % N];
    for (int k = 0; k < 9; k++) for (int i = ORDER[k]; i < n; i += 9) c[p++] = t[i];
    c[p] = 0;
}
void decrypt(const char *c, char *m, const int *o, const int *key) {
    int n = strlen(c), r = n / 9;
    for (int k = 0; k < 9; k++) for (int i = 0; i < r; i++) m[i * 9 + o[k]] = c[k * r + i];
    for (int i = 0; i < n; i++) m[i] = AL[(at(m[i]) - key[i % 12] + N) % N];
    m[n] = 0;
}
int next(int *a) {
    int i = 7, j = 8;
    while (i >= 0 && a[i] > a[i+1]) i--;
    if (i < 0) return 0;
    while (a[j] < a[i]) j--;
    int t = a[i]; a[i] = a[j]; a[j] = t;
    for (i++, j = 8; i < j; i++, j--) { t = a[i]; a[i] = a[j]; a[j] = t; }
    return 1;
}
int main() {
    char c[3][200], m[200];
    int o[9] = {0, 1, 2, 3, 4, 5, 6, 7, 8}, key[14], tried = 0, fit = 0;
    printf("Insider attack - Vino Aldrin E, 192511481\n\n");
    for (int i = 0; i < 3; i++) { encrypt(MSG[i], c[i]); printf("copied %d: %s\n", i + 1, c[i]); }
    clock_t t = clock();
    do {
        int pos[9], ok = 1;
        tried++;
        for (int k = 0; k < 9; k++) pos[o[k]] = k;
        for (int i = 0; i < 14 && ok; i++) {
            int a = strchr(AL, c[0][pos[i%9] * (strlen(c[0]) / 9) + i / 9]) - AL, b = strchr(AL, c[1][pos[i%9] * (strlen(c[1]) / 9) + i / 9]) - AL;
            key[i] = (a - at(HEAD[i]) + N) % N;
            ok = key[i] == (b - at(HEAD[i]) + N) % N && (i < 12 || key[i] == key[i-12]);
        }
        if (!ok) continue;
        fit++;
        decrypt(c[2], m, o, key);
        if (strstr(m, "DIAGNOSIS: ")) break;
    } while (next(o));
    printf("\ncolumn orders tried: %d of 362880, fit the header: %d, time %.2f s\n", tried, fit, (double)(clock() - t) / CLOCKS_PER_SEC);
    printf("key found: ");
    for (int i = 0; i < 12; i++) printf("%c", AL[key[i]]);
    printf("  columns:");
    for (int i = 0; i < 9; i++) printf(" %d", o[i] + 1);
    printf("\n\n");
    for (int i = 0; i < 3; i++) { decrypt(c[i], m, o, key); printf("opened %d: %s\n", i + 1, m); }
    return 0;
}
