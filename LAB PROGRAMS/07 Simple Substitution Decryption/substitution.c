/* Decrypting a simple substitution cipher with letter frequencies
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <string.h>
#ifdef _WIN32
#include <windows.h>
#endif
const char *text =
    "53‡‡†305))6*;4826)4‡.)4‡);806*;48†8¶60))85;;]8*;:‡*8†83"
    "(88)5*†;46(;88*96*?;8)*‡(;485);5*†2:*‡(;4956*2(5*—4)8¶8*"
    ";4069285);)6†8)4‡‡;1(‡9;48081;8:8‡1;48†85;4)485†528806*81"
    "(‡9;48;(88;4(‡?34;48)4‡;161;:188;‡?;";
char sym[40][5];               /* the different symbols, some need 2 or 3 bytes */
int msg[400], count[40], n, kinds;
void readText() {
    for (const char *p = text; *p;) {
        int len = 1, k;
        while ((p[len] & 0xC0) == 0x80) len++;
        for (k = 0; k < kinds; k++) if (strlen(sym[k]) == (size_t)len && !strncmp(sym[k], p, len)) break;
        if (k == kinds) { memcpy(sym[k], p, len); kinds++; }
        msg[n++] = k;
        count[k]++;
        p += len;
    }
}
void show(char *key) {         /* symbols that are not known yet are shown as . */
    for (int i = 0; i < n; i++) {
        putchar(key[msg[i]] ? key[msg[i]] : '.');
        if (i % 70 == 69) printf("\n");
    }
    printf("\n");
}
int find(const char *s) {
    for (int k = 0; k < kinds; k++) if (!strcmp(sym[k], s)) return k;
    return -1;
}
int main() {
    char key[40] = {0};
    int order[40], e, best = 0, t = 0, h = 0, pairs = 0;
    /* step 3: letters found by completing words such as "the tree", "thirteen", "degrees" */
    const char *rest[] = {"5a", "2b", "—c", "†d", "1f", "3g", "6i", "0l", "9m", "*n", "‡o", ".p", "(r", ")s", "?u", "¶v", "]w", ":y"};
#ifdef _WIN32
    SetConsoleOutputCP(65001);
#endif
    readText();
    for (int i = 0; i < kinds; i++) order[i] = i;
    for (int i = 0; i < kinds; i++) for (int j = i + 1; j < kinds; j++)
        if (count[order[j]] > count[order[i]]) { int x = order[i]; order[i] = order[j]; order[j] = x; }
    printf("Symbols in the message: %d, different symbols: %d\nMost frequent:", n, kinds);
    for (int i = 0; i < 6; i++) printf("  %s = %d", sym[order[i]], count[order[i]]);
    e = order[0];
    for (int i = 0; i + 1 < n; i++) if (msg[i] == e && msg[i+1] == e) pairs++;
    printf("\n\nStep 1: %s is the most frequent and is doubled %d times, so %s = e\n", sym[e], pairs, sym[e]);
    for (int i = 0; i + 2 < n; i++) {   /* most common group of three that ends with e */
        int c = 0;
        if (msg[i+2] != e || msg[i] == e || msg[i+1] == e) continue;
        for (int j = 0; j + 2 < n; j++) if (msg[j] == msg[i] && msg[j+1] == msg[i+1] && msg[j+2] == e) c++;
        if (c > best) { best = c; t = msg[i]; h = msg[i+1]; }
    }
    key[e] = 'e'; key[t] = 't'; key[h] = 'h';
    printf("Step 2: %s%s%s occurs %d times, so it is \"the\": %s = t, %s = h\n\n", sym[t], sym[h], sym[e], best, sym[t], sym[h]);
    show(key);
    for (int i = 0; i < 18; i++) {
        char s[5] = "";
        int len = strlen(rest[i]);
        memcpy(s, rest[i], len - 1);
        if (find(s) >= 0) key[find(s)] = rest[i][len-1];
    }
    printf("\nStep 3: the other letters are found by completing words\n");
    for (int c = 'a'; c <= 'z'; c++) for (int k = 0; k < kinds; k++) if (key[k] == c) printf("%s=%c ", sym[k], c);
    printf("\n\nPlaintext:\n");
    show(key);
    return 0;
}
