/* CSA5105 Assignment I, Task 6: five attacks, every attack on every cipher
   Vino Aldrin E, 192511481
   gcc -O2 -o attacks attacks.c -lm */
#include <math.h>
#include "ciphers.h"
#define Q (26*26*26*26)
static float quad[Q];            /* log10 of how common each four-letter group is */
static double one[26], two[676]; /* single letters and digrams, calculated from quad */
int gcd(int a, int b) { return b ? gcd(b, a % b) : a; }
void loadTables() {
    FILE *f = fopen("data/quad.bin", "rb");
    if (!f || fread(quad, sizeof(float), Q, f) != Q) { printf("data/quad.bin is missing\n"); exit(1); }
    fclose(f);
    for (int i = 0; i < Q; i++) two[i/676] += pow(10, quad[i]);
    for (int i = 0; i < 676; i++) one[i/26] += two[i];
    for (int i = 0; i < 676; i++) two[i] = log10(two[i]);
}
double english(const char *s) {   /* higher = looks more like English */
    double x = 0;
    for (int i = 0; s[i] && s[i+1] && s[i+2] && s[i+3]; i++)
        x += quad[(s[i]-'A')*17576 + (s[i+1]-'A')*676 + (s[i+2]-'A')*26 + s[i+3]-'A'];
    return x;
}
/* 1. caesar: try all 25 keys */
void bruteForce(const char *c, char *out, char *info) {
    char t[MAX], k[2] = "A";
    double best = -1e18;
    for (int i = 1; i < 26; i++) {
        k[0] = 'A' + i;
        vig(c, k, -1, t);
        if (english(t) > best) { best = english(t); strcpy(out, t); sprintf(info, "key %d", i); }
    }
}
/* 2. monoalphabetic: letter frequency, then swap two key letters while the text improves */
void frequency(const char *c, char *out, char *info) {
    int count[26] = {0}, a[26], b[26];
    char start[27] = {0}, k[27] = {0}, t[MAX];
    double best = -1e18;
    for (int i = 0; c[i]; i++) count[c[i]-'A']++;
    for (int i = 0; i < 26; i++) a[i] = b[i] = i;
    for (int i = 0; i < 26; i++) for (int j = i + 1; j < 26; j++) {
        int x;
        if (count[a[j]] > count[a[i]]) { x = a[i]; a[i] = a[j]; a[j] = x; }
        if (one[b[j]] > one[b[i]]) { x = b[i]; b[i] = b[j]; b[j] = x; }
    }
    for (int i = 0; i < 26; i++) start[a[i]] = 'A' + b[i];
    srand(1);
    for (int run = 0; run < 6; run++) {   /* run 0 uses the frequency guess, the others are shuffled */
        strcpy(k, start);
        for (int i = 0; run && i < 8; i++) { int x = rand() % 26, y = rand() % 26; char h = k[x]; k[x] = k[y]; k[y] = h; }
        mono(c, k, t);
        double s = english(t);
        for (int better = 1; better;) {
            better = 0;
            for (int i = 0; i < 26; i++) for (int j = i + 1; j < 26; j++) {
                char h = k[i]; k[i] = k[j]; k[j] = h;
                mono(c, k, t);
                double x = english(t);
                if (x > s) { s = x; better = 1; }
                else { h = k[i]; k[i] = k[j]; k[j] = h; }
            }
        }
        if (s > best) { best = s; mono(c, k, out); }
    }
    strcpy(info, "cipher table solved by swaps");
}
/* 3. vigenere: index of coincidence gives the key length, letter frequency gives each key letter */
void kasiskiIC(const char *c, char *out, char *info) {
    int n = strlen(c), len[21], votes = 0;
    double x[21] = {0}, best = -1e18;
    char w[21], word[21] = "", t[MAX];
    for (int m = 1; m <= 20; m++) { len[m] = m; x[m] = n / m > 1 ? ic(c, m) : 0; }
    for (int i = 1; i <= 20; i++) for (int j = i + 1; j <= 20; j++)
        if (x[len[j]] > x[len[i]]) { int h = len[i]; len[i] = len[j]; len[j] = h; }
    for (int q = 0; q <= 6; q++) {   /* the six best lengths and length 1 */
        int m = q < 6 ? len[q+1] : 1;
        for (int i = 0; i < m; i++) {
            double top = -1e18;
            for (int k = 0; k < 26; k++) {
                double s = 0;
                for (int j = i; j < n; j += m) s += log10(one[mod(c[j]-'A'-k)]);
                if (s > top) { top = s; w[i] = 'A' + k; }
            }
        }
        w[m] = 0;
        vig(c, w, -1, t);
        double s = english(t);
        if (s > best + 1e-6 || (s > best - 1e-6 && m < (int)strlen(word))) { best = s; strcpy(word, w); strcpy(out, t); }
    }
    int m = strlen(word);
    for (int d = 1; d < m; d++) {   /* MEDICSMEDICS is MEDICS */
        int same = m % d == 0;
        for (int i = d; i < m; i++) if (word[i] != word[i-d]) same = 0;
        if (same) { word[d] = 0; m = d; }
    }
    int all = 0;   /* kasiski: distance between repeated groups of three letters */
    for (int i = 0; i + 2 < n; i++) for (int j = i - 1; j >= 0; j--)
        if (!strncmp(c + i, c + j, 3)) { all++; if ((i - j) % m == 0) votes++; break; }
    sprintf(info, "key %s, %d of %d repeats fit length %d", word, votes, all, m);
}
/* 4. hill: every row of the inverse key gives every third letter, so rows are tested one at a time */
typedef struct { double s; int r[3]; } Row;
int cmp(const void *a, const void *b) { double x = ((Row*)a)->s, y = ((Row*)b)->s; return x < y ? 1 : x > y ? -1 : 0; }
void hillRows(const char *c, char *out, char *info) {
    static Row f[17576];
    int n = strlen(c), k = 0;
    double best = -1e18, lg[26];
    char t[MAX];
    for (int i = 0; i < 26; i++) lg[i] = log10(one[i]);
    for (int i = 0; i < 17576; i++) {
        int x = i / 676, y = i / 26 % 26, z = i % 26;
        if (gcd(gcd(x, y), gcd(z, 26)) > 1) continue;   /* cannot be a row of a matrix with an inverse */
        f[k].s = 0;
        for (int j = 0; j + 2 < n; j += 3) f[k].s += lg[(x*(c[j]-'A') + y*(c[j+1]-'A') + z*(c[j+2]-'A')) % 26];
        f[k].r[0] = x; f[k].r[1] = y; f[k++].r[2] = z;
    }
    qsort(f, k, sizeof(Row), cmp);
    for (int a = 0; a < 12; a++) for (int b = 0; b < 12; b++) for (int d = 0; d < 12; d++) {
        int m[3][3], inv[3][3];
        if (a == b || b == d || a == d) continue;
        memcpy(m[0], f[a].r, sizeof m[0]); memcpy(m[1], f[b].r, sizeof m[0]); memcpy(m[2], f[d].r, sizeof m[0]);
        if (!inverse(m, inv)) continue;
        hill(c, m, t);
        double s = english(t);
        if (s > best) {
            best = s;
            strcpy(out, t);
            strcpy(info, "key ");
            for (int i = 0; i < 9; i++) info[4+i] = 'A' + inv[i/3][i%3];
            info[13] = 0;
        }
    }
}
/* 5. columnar: try every order of 2 to 8 columns, digrams show which columns stand side by side */
static double side[8][8], wrap[8][8], topScore;
static int topOrder[8], topN;
void orders(int *o, int k, int n) {
    if (k == n) {
        double s = wrap[o[n-1]][o[0]];
        for (int i = 0; i + 1 < n; i++) s += side[o[i]][o[i+1]];
        if (s / n > topScore + 1e-9) { topScore = s / n; topN = n; memcpy(topOrder, o, n * sizeof(int)); }
        return;
    }
    for (int i = k; i < n; i++) {
        int h = o[k]; o[k] = o[i]; o[i] = h;
        orders(o, k + 1, n);
        h = o[k]; o[k] = o[i]; o[i] = h;
    }
}
void digrams(const char *c, char *out, char *info) {
    int len = strlen(c);
    char key[9] = "";
    topScore = -1e18;
    for (int n = 2; n <= 8; n++) {
        int r = len / n, o[8];
        if (len % n) continue;
        for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) {
            side[a][b] = wrap[a][b] = 0;
            for (int i = 0; i < r; i++) side[a][b] += two[(c[a*r+i]-'A')*26 + c[b*r+i]-'A'] / r;
            for (int i = 0; i + 1 < r; i++) wrap[a][b] += two[(c[a*r+i]-'A')*26 + c[b*r+i+1]-'A'] / r;
        }
        for (int i = 0; i < n; i++) o[i] = i;
        orders(o, 0, n);
    }
    for (int i = 0; i < topN; i++) key[i] = 'A' + topOrder[i];
    columnar(c, key, 1, out);
    sprintf(info, "column order %s (TRIAGE has the order FEDACB)", key);
}
/* hill with known plaintext: K = C x P^-1 from three known blocks */
void knownPlaintext(const char *p, const char *c) {
    for (int a = 0; a < 30; a += 3) for (int b = a + 3; b < 30; b += 3) for (int d = b + 3; d < 30; d += 3) {
        int at[3] = {a, b, d}, P[3][3], I[3][3];
        for (int i = 0; i < 9; i++) P[i/3][i%3] = p[at[i%3] + i/3] - 'A';
        if (!inverse(P, I)) continue;
        printf("Known plaintext on Hill, blocks %d %d %d: key ", a/3 + 1, b/3 + 1, d/3 + 1);
        for (int i = 0; i < 9; i++) {
            int s = 0;
            for (int q = 0; q < 3; q++) s += (c[at[q] + i/3] - 'A') * I[q][i%3];
            putchar('A' + s % 26);
        }
        printf("\n");
        return;
    }
    printf("Known plaintext on Hill: more known letters are needed\n");
}
int main() {
    static char note[MAX], c[5][MAX], t[MAX];
    char table[27], info[5][100], x[100];
    const char *cn[] = {"Caesar", "Mono", "Vigenere", "Hill", "Columnar"};
    const char *an[] = {"brute force", "letter frequency", "Kasiski and IC", "row by row", "digrams"};
    void (*attack[])(const char*, char*, char*) = {bruteForce, frequency, kasiskiIC, hillRows, digrams};
    int k[3][3], n = readNote("data/note.txt", note);
    loadTables();
    makeTable("PHARMACY", table);
    hillKey("HOSPITALS", k);
    vig(note, "D", 1, c[0]);   /* D = shift 3 */
    mono(note, table, c[1]);
    vig(note, "MEDICS", 1, c[2]);
    hill(note, k, c[3]);
    columnar(note, "TRIAGE", 0, c[4]);
    printf("Letters in the note: %d\nIndex of coincidence:", n);
    for (int i = 0; i < 5; i++) printf(" %s %.4f", cn[i], ic(c[i], 1));
    printf("\n\nLetters recovered in %%\n%-18s", "");
    for (int i = 0; i < 5; i++) printf("%10s", cn[i]);
    for (int a = 0; a < 5; a++) {
        printf("\n%-18s", an[a]);
        for (int i = 0; i < 5; i++) {
            int same = 0;
            attack[a](c[i], t, x);
            for (int j = 0; j < n; j++) same += t[j] == note[j];
            printf("%10.1f", 100.0 * same / n);
            if (a == i) strcpy(info[a], x);
        }
    }
    printf("\n\n");
    for (int i = 0; i < 5; i++) printf("%s: %s\n", cn[i], info[i]);
    knownPlaintext(note, c[3]);
    return 0;
}
