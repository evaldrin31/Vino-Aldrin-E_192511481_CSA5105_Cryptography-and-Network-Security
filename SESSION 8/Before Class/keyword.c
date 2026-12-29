/* Monoalphabetic cipher with the cipher sequence made from a keyword
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <string.h>
#include <ctype.h>
int main() {
    char word[100], text[200], enc[200], key[27] = "";
    int used[26] = {0}, k = 0, i;
    printf("Enter the keyword: ");
    if (!fgets(word, sizeof word, stdin)) return 1;
    for (i = 0; word[i]; i++) {         /* keyword first, each letter only once */
        int c = toupper((unsigned char)word[i]) - 'A';
        if (c >= 0 && c < 26 && !used[c]) { used[c] = 1; key[k++] = 'A' + c; }
    }
    for (i = 0; i < 26; i++) if (!used[i]) key[k++] = 'A' + i;   /* then the unused letters */
    printf("Enter the plaintext: ");
    if (!fgets(text, sizeof text, stdin)) return 1;
    text[strcspn(text, "\n")] = 0;
    printf("\nplain:  ");
    for (i = 0; i < 26; i++) printf("%c ", 'a' + i);
    printf("\ncipher: ");
    for (i = 0; i < 26; i++) printf("%c ", key[i]);
    for (i = 0; text[i]; i++)
        enc[i] = isalpha((unsigned char)text[i]) ? key[tolower((unsigned char)text[i]) - 'a'] : text[i];
    enc[i] = 0;
    printf("\n\nCiphertext: %s\nDecrypted:  ", enc);
    for (i = 0; enc[i]; i++)
        putchar(isupper((unsigned char)enc[i]) ? 'a' + (strchr(key, enc[i]) - key) : enc[i]);
    printf("\n");
    return 0;
}
