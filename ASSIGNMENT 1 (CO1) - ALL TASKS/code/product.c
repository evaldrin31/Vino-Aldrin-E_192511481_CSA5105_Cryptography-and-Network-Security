/* Vino Aldrin E, 192511481
   CSA5105 Assignment 1, Task 7: Vigenere, then columnar transposition. One layer hides the other,
   but an attacker who tries every column order gets the repeating key back */
#include <stdio.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define L 420
const char *NOTE = "PATIENTIDTWOZEROFOUREIGHTONEDIAGNOSISTYPETWODIABETESWITHHIGHBLOODPRESSURETHEPATIENTREPORTSTHIRSTTIREDNESSANDBLURREDVISIONFORTHELASTTHREEMONTHSFASTINGBLOODSUGARISHIGHANDTHEKIDNEYTESTISNORMALPRESCRIPTIONMETFORMINTWICEDAILYAFTERFOODANDAMLODIPINEONCEINTHEMORNINGTHENURSESHOULDCHECKTHEFEETFORWOUNDSATEVERYVISITPLEASEADVISEONDIETWALKINGANDSALTINTAKEREPEATTHESUGARTESTAFTERFOURWEEKSANDSENDTHEREPORTTOTHECENTRALHOSPITALFORASPECI";
const double ENG[26] = {8.2, 1.5, 2.8, 4.3, 12.7, 2.2, 2.0, 6.1, 7.0, 0.15, 0.77, 4.0, 2.4, 6.7, 7.5, 1.9, 0.1, 6.0, 6.3, 9.1, 2.8, 1.0, 2.4, 0.15, 2.0, 0.07};
double ic(const char *s, int from, int step) {
    int h[26] = {0}, n = 0;
    double t = 0;
    for (int i = from; i < L; i += step, n++) h[s[i] - 'A']++;
    for (int i = 0; i < 26; i++) t += h[i] * (h[i] - 1.0);
    return t / (n * (n - 1.0));
}
double every(const char *s, int m) { double t = 0; for (int i = 0; i < m; i++) t += ic(s, i, m); return t / m; }
void vigenere(const char *p, char *c, const char *k) { for (int i = 0; i < L; i++) c[i] = (p[i] + k[i % strlen(k)] - 130) % 26 + 'A'; c[L] = 0; }
void columnar(const char *p, char *c, const char *k) {
    int n = strlen(k), q = 0;
    for (char x = 'A'; x <= 'Z'; x++) for (int j = 0; j < n; j++) if (k[j] == x) for (int i = j; i < L; i += n) c[q++] = p[i];
    c[L] = 0;
}
int next(int *a, int n) {
    int i = n - 2, j = n - 1, t;
    while (i >= 0 && a[i] > a[i+1]) i--;
    if (i < 0) return 0;
    while (a[j] < a[i]) j--;
    t = a[i]; a[i] = a[j]; a[j] = t;
    for (i++, j = n - 1; i < j; i++, j--) { t = a[i]; a[i] = a[j]; a[j] = t; }
    return 1;
}
int main() {
    char v[L+1], c[L+1], both[L+1], u[L+1], best[L+1] = "", key[13] = "";
    int n = 7, o[7] = {0, 1, 2, 3, 4, 5, 6}, len = 0, tried = 0, right = 0;
    double top = 0;
    vigenere(NOTE, v, "MEDICS"); columnar(NOTE, c, "THERAPY"); columnar(v, both, "THERAPY");
    printf("Product cipher - Vino Aldrin E, 192511481\n\n%-22s%8s%16s\n", "420 letters", "IC", "IC every 6th");
    printf("%-22s%8.4f%16.4f\n%-22s%8.4f%16.4f\n%-22s%8.4f%16.4f\n%-22s%8.4f%16.4f\n", "plain text", ic(NOTE, 0, 1), every(NOTE, 6), "Vigenere", ic(v, 0, 1), every(v, 6), "columnar", ic(c, 0, 1), every(c, 6), "Vigenere + columnar", ic(both, 0, 1), every(both, 6));
    printf("\nboth layers: %.60s...\n", both);
    clock_t t = clock();
    do {
        tried++;
        for (int k = 0; k < n; k++) for (int i = 0; i < L / n; i++) u[i * n + o[k]] = both[k * (L / n) + i];
        u[L] = 0;
        for (int m = 2; m <= 12; m++) { double x = every(u, m) - 0.0003 * m; if (x > top) { top = x; len = m; strcpy(best, u); } }
    } while (next(o, n));
    for (int g = 0; g < len; g++) {
        double b = -1e9;
        for (int k = 0; k < 26; k++) { double s = 0; for (int i = g; i < L; i += len) s += log(ENG[(best[i] - 'A' - k + 26) % 26]); if (s > b) { b = s; key[g] = 'A' + k; } }
    }
    for (int i = 0; i < L; i++) { u[i] = (best[i] - key[i % len] + 26) % 26 + 'A'; right += u[i] == NOTE[i]; }
    printf("attack: %d column orders x 11 key lengths, %.2f s\n", tried, (double)(clock() - t) / CLOCKS_PER_SEC);
    printf("best IC %.4f at key length %d, key %s, %d of %d letters right\n%.60s...\n", every(best, len), len, key, right, L, u);
    return 0;
}
