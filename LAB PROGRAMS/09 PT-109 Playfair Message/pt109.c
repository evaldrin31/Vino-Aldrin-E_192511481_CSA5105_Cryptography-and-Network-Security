/* PT-109 message in Playfair code, key ROYAL NEW ZEALAND NAVY
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <string.h>
#include <ctype.h>
int main() {
    const char *word = "ROYAL NEW ZEALAND NAVY" "ABCDEFGHIKLMNOPQRSTUVWXYZ";
    const char *msg = "KXJEY UREBE ZWEHE WRYTU HEYFS KREHE GOYFI WTTTU OLKSY CAJPO "
                      "BOTEI ZONTX BYBNT GONEY CUZWR GDSON SXBOU YWRHE BAAHY USEDQ";
    char m[26] = "", c[200];
    int k = 0, n = 0;
    for (int i = 0; word[i]; i++)
        if (word[i] != ' ' && !strchr(m, word[i])) m[k++] = word[i];
    printf("Key matrix (ROYAL NEW ZEALAND NAVY):\n");
    for (int i = 0; i < 25; i++) printf(" %c%s", m[i], i % 5 == 4 ? "\n" : "");
    for (int i = 0; msg[i]; i++)
        if (isalpha((unsigned char)msg[i])) c[n++] = msg[i] == 'J' ? 'I' : msg[i];
    printf("\nCiphertext:\n%s\n\nPlaintext:\n", msg);
    for (int i = 0; i + 1 < n; i += 2) {
        int a = strchr(m, c[i]) - m, b = strchr(m, c[i+1]) - m;
        if (a == b)                     /* the sender left the double letter TT as it is */
            printf("%c%c", c[i], c[i+1]);
        else if (a / 5 == b / 5)        /* same row: letter to the left */
            printf("%c%c", m[a/5*5 + (a+4) % 5], m[b/5*5 + (b+4) % 5]);
        else if (a % 5 == b % 5)        /* same column: letter above */
            printf("%c%c", m[(a+20) % 25], m[(b+20) % 25]);
        else                            /* rectangle: other corner */
            printf("%c%c", m[a/5*5 + b%5], m[b/5*5 + a%5]);
    }
    printf("\n");
    return 0;
}
