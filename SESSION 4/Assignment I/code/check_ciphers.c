/* CSA5105 Assignment I, Task 4 and 5: checks the worked results of the report
   Vino Aldrin E, 192511481
   gcc -o check_ciphers check_ciphers.c */
#include "ciphers.h"
int gcd(int a, int b) { return b ? gcd(b, a % b) : a; }
void show(const char *name, const char *c, const char *back, const char *m) {
    printf("%-15s%s  decrypts back: %s\n", name, c, strcmp(back, m) ? "no" : "yes");
}
double keys(int n) {   /* number of n x n matrices that have an inverse mod 26 */
    double r = 1, p2 = 1, p13 = 1, a = 1, b = 1;
    for (int i = 0; i < n; i++) { p2 *= 2; p13 *= 13; }
    for (int i = 0; i < n; i++) { r *= (p2 - a) * (p13 - b); a *= 2; b *= 13; }
    return r;
}
int main() {
    const char *m = "DIAGNOSISTYPETWODIABETES";
    char t[27], c[50], d[50];
    int k[3][3], ki[3][3], found = 0;
    makeTable("PHARMACY", t);
    mono(m, t, c); monoBack(c, t, d); show("Monoalphabetic", c, d, m);
    vig(m, "MEDICS", 1, c); vig(c, "MEDICS", -1, d); show("Vigenere", c, d, m);
    hillKey("HOSPITALS", k);
    if (!inverse(k, ki)) { printf("K has no inverse\n"); return 1; }
    hill(m, k, c); hill(c, ki, d); show("Hill 3x3", c, d, m);
    columnar(m, "TRIAGE", 0, c); columnar(c, "TRIAGE", 1, d); show("Columnar", c, d, m);
    printf("det K = %d = %d (mod 26), gcd = %d\nK inverse =", det(k), mod(det(k)), gcd(mod(det(k)), 26));
    for (int i = 0; i < 9; i++) printf("%s%d", i % 3 ? " " : "  ", ki[i/3][i%3]);
    printf("\nK x K inverse mod 26 =");
    for (int i = 0; i < 9; i++) {
        int s = 0;
        for (int q = 0; q < 3; q++) s += k[i/3][q] * ki[q][i%3];
        printf("%s%d", i % 3 ? " " : "  ", s % 26);
    }
    for (int i = 0; i < 26*26*26*26; i++) {
        int x = (i/17576) * (i%26) - (i/676%26) * (i/26%26);
        if (gcd(mod(x), 26) == 1) found++;
    }
    printf("\n2x2 keys: formula %.0f, counted by testing all 456976 matrices %d\n", keys(2), found);
    printf("3x3 keys: %.0f\n", keys(3));
    return 0;
}
